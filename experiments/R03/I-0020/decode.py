"""I-0020. Read only the pinned S-0191 suffix and Zenodo record metadata."""

from datetime import datetime, timezone
from hashlib import sha256
import io
import json
import platform
import sys
from urllib.error import HTTPError
from urllib.request import build_opener, HTTPRedirectHandler, Request

import pyarrow as pa
import pyarrow.parquet as pq

from range_reader import RangeReader


RECORD = "13318553"
NAME = "INR18650_MJ1_12.parquet"
FILE_URL = f"https://zenodo.org/records/{RECORD}/files/{NAME}?download=1"
API_URL = f"https://zenodo.org/api/records/{RECORD}"
LENGTH = 2953732921
TAIL = 262144
TAIL_SHA = "c893ebaaf6e81c17311730260853e6f556bd8711b942d07811c727b2b4b96f68"
MIB = 1 << 20
TEST = 2818574758
STEPS = (29, 32)
PROJECT = ("test_id", "step_id", "Time [datetime]", "Voltage [V]", "Current [A]",
           "Power [W]", "Temperature [degC]")
STATS = ("test_id", "step_id", "Time [datetime]", "StepTime [s]")


def utc():
    return datetime.now(timezone.utc).isoformat()


def error_text(exc):
    return f"{type(exc).__name__}: {exc}"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def metarecord():
    """Keep the one MiB budget across both attempts, even on parse failure."""
    audit = []
    remaining = MIB
    opener = build_opener(NoRedirect())
    for attempt in (1, 2):
        if not remaining:
            break
        entry = dict(utc=utc(), attempt=attempt, bytes=0)
        audit.append(entry)
        body = bytearray()
        try:
            request = Request(API_URL, headers={"Accept": "application/json",
                                                "Accept-Encoding": "identity"})
            with opener.open(request, timeout=30) as response:
                entry.update(status=response.status, etag=response.headers.get("ETag"),
                             last_modified=response.headers.get("Last-Modified"))
                length = response.headers.get("Content-Length")
                if response.status != 200 or (length is not None and int(length) > remaining):
                    raise ValueError("unexpected status or oversized API body")
                while remaining:
                    chunk = response.read(min(65536, remaining))
                    if not chunk:
                        break
                    body.extend(chunk)
                    remaining -= len(chunk)
                if ((length is not None and len(body) != int(length))
                        or (length is None and not remaining)):
                    raise ValueError("incomplete or unbounded API response")
            record = json.loads(body)
            metadata = record["metadata"]
            license_id = (metadata.get("license") or {}).get("id")
            files = record["files"]
            matches = [f for f in files if f["key"] == NAME]
            checks = dict(record=str(record.get("id")) == RECORD,
                          version=metadata.get("version") == "1.0.0",
                          file=len(matches) == 1 and matches[0].get("size") == LENGTH,
                          license=str(license_id).lower() == "cc-by-4.0")
            return dict(url=API_URL, audit=audit, status="read", checks=checks,
                        record_id=record.get("id"), version=metadata.get("version"),
                        doi=record.get("doi"), license_id=license_id, files_count=len(files),
                        matches=[{k: f.get(k) for k in ("key", "size", "checksum")} for f in matches])
        except HTTPError as exc:
            entry.update(status=exc.code, error=error_text(exc))
            exc.close()
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            entry["error"] = error_text(exc)
        finally:
            entry.update(bytes=len(body), sha256=sha256(body).hexdigest() if body else None)
    return dict(url=API_URL, audit=audit, status="unknown")


class SuffixOnly(io.RawIOBase):
    """Provide original offsets to Arrow with no network or data-page interface."""

    def __init__(self, data):
        self.data = data
        self.position = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        self.position = (0, self.position, LENGTH)[whence] + offset
        return self.position

    def read(self, size=-1):
        if not LENGTH - TAIL <= self.position <= LENGTH:
            raise OSError("Arrow requested bytes outside the verified suffix")
        n = LENGTH - self.position if size < 0 else min(size, LENGTH - self.position)
        start = self.position - (LENGTH - TAIL)
        self.position += n
        return self.data[start:start + n]


def bounds(column):
    # Keep physical values. INT64 timestamps retain sub-microsecond precision.
    try:
        stats = column.statistics
        if stats is not None and stats.has_min_max:
            return dict(min_raw=stats.min_raw, max_raw=stats.max_raw,
                        physical=column.physical_type, null_count=stats.null_count)
    except (ValueError, TypeError, OverflowError, NotImplementedError) as exc:
        return dict(unknown=error_text(exc))
    return dict(unknown="min/max unavailable")


def inventory(data):
    if data[-4:] != b"PAR1":
        raise ValueError("invalid Parquet end marker")
    footer_size = int.from_bytes(data[-8:-4], "little")
    if not 0 < footer_size <= TAIL - 8:
        raise ValueError("footer outside verified suffix")
    parquet = pq.ParquetFile(SuffixOnly(data), pre_buffer=False)
    metadata = parquet.metadata
    schema = parquet.schema_arrow
    missing = [key for key in PROJECT if schema.names.count(key) != 1]
    groups = []
    for i in range(metadata.num_row_groups):
        rg = metadata.row_group(i)
        cols = {rg.column(j).path_in_schema: rg.column(j) for j in range(rg.num_columns)}
        stats = {k: bounds(cols[k]) if k in cols else dict(unknown="field absent") for k in STATS}
        exclusions, uncertain = [], []
        for key, low, high in (("test_id", TEST, TEST), ("step_id", *STEPS)):
            lo, hi = stats[key].get("min_raw"), stats[key].get("max_raw")
            if (key in missing or type(lo) is not int or type(hi) is not int or lo > hi
                    or not pa.types.is_integer(schema.field(key).type)
                    or pa.types.is_unsigned_integer(schema.field(key).type) and lo < 0):
                uncertain.append(key)
            elif hi < low or lo > high:
                exclusions.append(key)
        chunks = {key: dict(compressed_bytes=cols[key].total_compressed_size,
                            codec=cols[key].compression) for key in PROJECT if key in cols}
        groups.append(dict(index=i, rows=rg.num_rows, statistics=stats,
                           excluded_by=exclusions, uncertain_predicates=uncertain,
                           projection=chunks,
                           compressed_bytes=sum(v["compressed_bytes"] for v in chunks.values())))
    if sum(g["rows"] for g in groups) != metadata.num_rows:
        raise ValueError("row counts inconsistent")
    possible = [g for g in groups if not g["excluded_by"]]
    return dict(footer_bytes=footer_size, rows=metadata.num_rows, groups=groups,
                group_count=metadata.num_row_groups, created_by=metadata.created_by,
                fields=[dict(name=f.name, type=str(f.type)) for f in schema],
                possible_groups=[g["index"] for g in possible],
                missing_or_nonunique_projection=missing,
                possible_compressed_bytes=sum(g["compressed_bytes"] for g in possible),
                projection_scope="Named columns only, excluding request overhead. "
                                 "Ranges can overlap without a joint match. Units from labels only.")


def main():
    report = dict(utc=utc(), python=sys.version, command=sys.argv, machine=platform.machine(),
                  pyarrow=pa.__version__, url=FILE_URL, length=LENGTH, test=TEST, steps=STEPS,
                  specimen="MJ1-028", device=240022, unit=6, channel=4, failures=[])
    reader = None
    try:
        if (sys.version_info[:3] != (3, 14, 7) or platform.machine().upper() != "AMD64"
                or platform.python_implementation() != "CPython" or pa.__version__ != "23.0.1"):
            raise RuntimeError("environment differs from frozen versions")
        reader = RangeReader(FILE_URL, length=LENGTH, max_bytes=8 * MIB,
                             max_requests=32, max_range=MIB)
        reader.seek(LENGTH - TAIL)
        data = reader.read(TAIL)
        report["suffix"] = dict(start=LENGTH - TAIL, end_inclusive=LENGTH - 1,
                                bytes=len(data), sha256=sha256(data).hexdigest())
        if len(data) != TAIL or report["suffix"]["sha256"] != TAIL_SHA:
            raise ValueError("S-0191 suffix identity failure")
        report["footer"] = inventory(data)
    except Exception as exc:
        report["failures"].append(error_text(exc))
    finally:
        if reader is not None:
            report.update(audit=reader.audit, bytes_read=reader.bytes_read, requests=reader.requests)
            reader.close()
    try:
        report["metadata"] = metarecord()
    except Exception as exc:
        report["failures"].append(error_text(exc))
    report["status"] = ("failure" if report["failures"] else
                        "potential" if report["footer"]["possible_groups"] else "no_candidate")
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False, default=str))
    return int(bool(report["failures"]))


if __name__ == "__main__":
    raise SystemExit(main())
