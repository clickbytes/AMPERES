"""I-0021. Select the first bounded, contiguous HYDRA step block in physical order."""

from datetime import datetime, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
import platform
import sys
import tempfile

import pyarrow as pa
import pyarrow.parquet as pq

from range_reader import RangeReader


URL = "https://zenodo.org/records/13318553/files/INR18650_MJ1_12.parquet?download=1"
LENGTH = 2953732921
TAIL = 262144
DIGEST = "c893ebaaf6e81c17311730260853e6f556bd8711b942d07811c727b2b4b96f68"
BATCH = 8192
ROW_LIMIT = 1048576
WITNESS_LIMIT = 16384
KEY = ("dev_uid", "unit_id", "chl_id", "test_id")
TARGET = (240022, 6, 4, 2818574758)
RUN = KEY + ("step_id", "step_type", "step_changecount", "Cycle [#]")
CLOCK, STEP = "Time [datetime]", "StepTime [s]"
CURRENT, VOLTAGE, POWER, TEMP = "Current [A]", "Voltage [V]", "Power [W]", "Temperature [degC]"
FIELDS = KEY + ("seq_id", "step_type", "step_changecount", "Cycle [#]", "step_id",
                CLOCK, STEP, CURRENT, VOLTAGE, POWER, TEMP)
START_UTC = "2021-01-18T08:24:21+00:00"
START_MS = int(datetime.fromisoformat(START_UTC).timestamp()) * 1000


def finite(x):
    return isinstance(x, (int, float)) and math.isfinite(x)


def portable(x):
    if isinstance(x, float) and not math.isfinite(x):
        return "NaN" if math.isnan(x) else ("Infinity" if x > 0 else "-Infinity")
    return x


def selected(row):
    return tuple(row[k] for k in KEY) == TARGET and row["step_id"] in (29, 30, 31, 32)


def split(previous, current):
    if any(previous[k] != current[k] for k in RUN):
        return True
    if previous[CLOCK] is None or current[CLOCK] is None or current[CLOCK] <= previous[CLOCK]:
        return True
    return (finite(previous[STEP]) and finite(current[STEP])
            and current[STEP] < previous[STEP])


def summarize(rows, before, after):
    first, last = rows[0], rows[-1]
    deltas = [b[CLOCK] - a[CLOCK] for a, b in zip(rows, rows[1:])]
    electrical = [r for r in rows if all(finite(r[k]) for k in (VOLTAGE, CURRENT, POWER))]
    result = dict(group=0, start_row=first["row"], end_row=last["row"], count=len(rows),
                  censored_before=before, censored_after=after,
                  start_ms=first[CLOCK], end_ms=last[CLOCK],
                  start_step_s=first[STEP], end_step_s=last[STEP],
                  dt_min_ms=min(deltas, default=None), dt_max_ms=max(deltas, default=None),
                  finite_electrical_rows=len(electrical), stats={}, null_mask_sha256={},
                  counts={})
    result.update({k: first[k] for k in RUN})
    for sign, label in ((-1, "max_abs_p_minus_vi"), (1, "max_abs_p_plus_vi")):
        result[label] = max((abs(r[POWER] + sign * r[VOLTAGE] * r[CURRENT])
                             for r in electrical), default=None)
    for name in FIELDS:
        values = [r[name] for r in rows]
        mask = bytes(x is None for x in values)
        valid = [x for x in values if finite(x)]
        result["null_mask_sha256"][name] = sha256(mask).hexdigest()
        stats = dict(null=sum(mask), nonfinite=len(rows) - len(valid) - sum(mask), finite=len(valid))
        result["counts"][name] = stats.copy()
        if name in (VOLTAGE, CURRENT, POWER, TEMP):
            stats.update(min=min(valid, default=None), max=max(valid, default=None),
                         mean=math.fsum(valid) / len(valid) if valid else None)
            result["stats"][name] = stats
    return result


def runs(witness):
    rows = witness["rows"]
    start = 0
    for end in range(1, len(rows) + 1):
        if end == len(rows) or split(rows[end - 1], rows[end]):
            yield summarize(rows[start:end], start == 0 and witness["censored_before"],
                            end == len(rows) and witness["censored_after"])
            start = end


def scan(reader, report, witness):
    reader.seek(LENGTH - TAIL)
    suffix = reader.read(TAIL)
    report["suffix_sha256"] = sha256(suffix).hexdigest()
    if len(suffix) != TAIL or report["suffix_sha256"] != DIGEST:
        raise ValueError("S-0191 suffix mismatch")
    reader.seek(0)
    pf = pq.ParquetFile(reader, pre_buffer=False, buffer_size=65536)
    schema = pf.schema_arrow
    if any(schema.names.count(k) != 1 for k in FIELDS):
        raise ValueError("missing or nonunique column")
    if schema.field(CLOCK).type != pa.timestamp("ms", tz="UTC"):
        raise ValueError("timestamp unit or timezone mismatch")
    batches = pf.iter_batches(batch_size=BATCH, row_groups=[0], columns=list(FIELDS),
                              use_threads=False)
    previous = None
    rows = witness["rows"]
    while report["decoded_rows"] + BATCH <= ROW_LIMIT:
        batch = next(batches, None)
        if batch is None:
            return "group_end"
        report["decoded_rows"] += batch.num_rows
        columns = []
        for k in FIELDS:
            col = batch.column(batch.schema.get_field_index(k))
            columns.append((col.cast(pa.int64()) if k == CLOCK else col).to_pylist())
        for values in zip(*columns, strict=True):
            row = dict(zip(FIELDS, map(portable, values), strict=True))
            row["row"] = report["examined_rows"]
            report["examined_rows"] += 1
            if row["row"] == 0:
                report["first_file_time_ms"] = row[CLOCK]
            if selected(row):
                if not rows:
                    witness["boundary_before"] = previous
                    witness["censored_before"] = previous is None
                rows.append(row)
                if len(rows) + int(witness["boundary_before"] is not None) >= WITNESS_LIMIT:
                    return "witness_cap"
            elif rows:
                witness["boundary_after"] = row
                witness["censored_after"] = False
                return "block_end"
            else:
                previous = row
    return "row_cap"


def main():
    report = dict(utc=datetime.now(timezone.utc).isoformat(), python=sys.version,
                  machine=platform.machine(), pyarrow=pa.__version__, url=URL, length=LENGTH,
                  group=0, specimen="MJ1-028", target=TARGET, metadata_start_utc=START_UTC,
                  decoded_rows=0, examined_rows=0, errors=[], runs=[],
                  normalization_025P_verified=False, eligibility="unknown")
    witness = dict(boundary_before=None, rows=[], boundary_after=None,
                   censored_before=True, censored_after=True)
    reader = output = None
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: python -B decode.py TEMP_WITNESS.json")
        dest = Path(sys.argv[1]).resolve()
        if not dest.is_relative_to(Path(tempfile.gettempdir()).resolve()):
            raise ValueError("witness must be in the temporary directory")
        if (platform.python_implementation() != "CPython" or sys.version_info[:3] != (3, 14, 7)
                or report["machine"].upper() != "AMD64" or pa.__version__ != "23.0.1"):
            raise ValueError("unsealed environment")
        output = dest.open("xb")
        reader = RangeReader(URL, length=LENGTH, max_requests=160, max_bytes=48 << 20,
                             max_read=8 << 20, max_range=1 << 20, cache_bytes=48 << 20)
        report["stop"] = scan(reader, report, witness)
    except Exception as exc:
        report["stop"] = "failure"
        report["errors"].append(f"{type(exc).__name__}: {exc}")
    finally:
        if reader is not None:
            report.update(requests=reader.requests, bytes_read=reader.bytes_read,
                          cache_hits=reader.cache_hits, audit=reader.audit)
            reader.close()
    try:
        if output is not None:
            with output:
                data = json.dumps(witness, allow_nan=False, separators=(",", ":")).encode("utf-8")
                output.write(data)
            report["witness_sha256"] = sha256(data).hexdigest()
        rows = witness["rows"]
        report.update(selected_rows=len(rows), censored_before=witness["censored_before"],
                      censored_after=witness["censored_after"])
        for label, stamp in (("file", report.get("first_file_time_ms")),
                             ("block", rows[0][CLOCK] if rows else None)):
            report[label + "_minus_metadata_start_ms"] = None if stamp is None else stamp - START_MS
        report["runs"] = list(runs(witness))
        report["finite_sample_found"] = any(r["finite_electrical_rows"] for r in report["runs"])
        print(json.dumps(report, allow_nan=False, indent=2, sort_keys=True))
    except Exception as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
        report["runs"] = []
        print(json.dumps(report, allow_nan=False, indent=2, sort_keys=True))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
