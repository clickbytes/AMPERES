"""I-0024. Recorder consistency over two fixed, within-step time intervals."""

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
INTERVALS = ((349496, 352384), (356931, 359819))
IDENTITY = ("dev_uid", "unit_id", "chl_id", "test_id", "step_id")
TARGET = (240022, 6, 4, 2818574758, 31)
CLOCK = "Time [datetime]"
FIELDS = IDENTITY + (CLOCK, "StepTime [s]", "Power [W]", "Energy [Wh]")
BATCH = 8192
ROW_LIMIT = 1048576


def scan(reader, report, windows):
    reader.seek(LENGTH - TAIL)
    suffix = reader.read(TAIL)
    report["suffix_sha256"] = sha256(suffix).hexdigest()
    if len(suffix) != TAIL or report["suffix_sha256"] != DIGEST:
        raise ValueError("S-0191 suffix mismatch")
    reader.seek(0)
    pf = pq.ParquetFile(reader, pre_buffer=False, buffer_size=65536)
    schema = pf.schema_arrow
    if any(schema.names.count(k) != 1 for k in FIELDS):
        raise ValueError("missing or nonunique field")
    if schema.field(CLOCK).type != pa.timestamp("ms", tz="UTC"):
        raise ValueError("unexpected UTC clock type")
    batches = pf.iter_batches(batch_size=BATCH, row_groups=[0], columns=list(FIELDS),
                              use_threads=False)
    while report["decoded_rows"] <= INTERVALS[-1][1]:
        start = report["decoded_rows"]
        if start + BATCH > ROW_LIMIT:
            raise ValueError("row cap")
        batch = next(batches, None)
        if batch is None or not batch.num_rows:
            raise ValueError("group zero ended before the last window")
        report["decoded_rows"] += batch.num_rows
        for window in windows:
            lo = max(start, window["start_row"])
            hi = min(report["decoded_rows"], window["end_row"] + 1)
            if lo >= hi:
                continue
            subset = batch.slice(lo - start, hi - lo)
            columns = []
            for name in FIELDS:
                column = subset.column(subset.schema.get_field_index(name))
                if name == CLOCK:
                    column = column.cast(pa.int64())
                columns.append(column.to_pylist())
            for offset, values in enumerate(zip(*columns, strict=True), lo):
                if values[:5] != TARGET:
                    window.setdefault("reason", f"identity mismatch at row {offset}")
                    continue
                stamp, step, power, energy = values[5:]
                window["rows"].append(dict(row=offset, time_ms=stamp, step_s=step,
                                           power_W=power, energy_Wh=energy))


def validate(window):
    if "reason" in window:
        return window["reason"]
    rows = window["rows"]
    if len(rows) != 2889:
        return f"expected 2889 rows, retained {len(rows)}"
    for i, row in enumerate(rows):
        if row["row"] != window["start_row"] + i:
            return f"row discontinuity at offset {i}"
        if type(row["time_ms"]) is not int:
            return f"missing UTC time at offset {i}"
        if i and row["time_ms"] - rows[i - 1]["time_ms"] != 1000:
            return f"UTC increment mismatch at offset {i}"
        if row["step_s"] != i + 1:
            return f"unexpected step time at offset {i}"
        if any(row[k] is None or not math.isfinite(row[k]) for k in ("power_W", "energy_Wh")):
            return f"missing or nonfinite channel at offset {i}"
    return None


def summary(window):
    rows = window["rows"]
    result = dict(start_row=window["start_row"], end_row=window["end_row"],
                  count=len(rows), status="unresolved", passed=False,
                  utc_span_s=None, step_span_s=None, utc_Wh=None, step_Wh=None,
                  delta_Wh=None, relative_mag_error=None)
    reason = validate(window)
    if reason:
        window.update(status="unresolved", reason=reason, rows=[])
        result["reason"] = reason
        return result

    def integrate(key, seconds_per_unit):
        return math.fsum(
            (left["power_W"] + right["power_W"]) * 0.5
            * (right[key] - left[key]) * seconds_per_unit
            for left, right in zip(rows, rows[1:])
        ) / 3600

    utc = integrate("time_ms", 0.001)
    step = integrate("step_s", 1)
    first, last = rows[0], rows[-1]
    delta = last["energy_Wh"] - first["energy_Wh"]
    relative = abs(abs(delta) - abs(utc)) / abs(utc) if utc != 0 else None
    clocks_ok = abs(utc - step) <= 1e-10
    magnitude_ok = relative is not None and relative <= 0.005
    changes = [r["energy_Wh"] - l["energy_Wh"] for l, r in zip(rows, rows[1:])]
    result.update(status="resolved", passed=clocks_ok and magnitude_ok,
                  utc_span_s=(last["time_ms"] - first["time_ms"]) // 1000,
                  step_span_s=last["step_s"] - first["step_s"],
                  utc_Wh=utc, step_Wh=step, delta_Wh=delta, relative_mag_error=relative,
                  clock_agreement=clocks_ok, magnitude_agreement=magnitude_ok,
                  energy_increases=sum(x > 0 for x in changes),
                  energy_decreases=sum(x < 0 for x in changes),
                  energy_unchanged=sum(x == 0 for x in changes),
                  negative_power_samples=sum(r["power_W"] < 0 for r in rows),
                  positive_power_samples=sum(r["power_W"] > 0 for r in rows))
    if relative is None:
        result.update(status="unresolved", reason="zero integral, relative error undefined")
    window["status"] = result["status"]
    return result


def main():
    windows = [dict(start_row=a, end_row=b, rows=[]) for a, b in INTERVALS]
    report = dict(utc=datetime.now(timezone.utc).isoformat(), python=sys.version,
                  machine=platform.machine(), pyarrow=pa.__version__, url=URL, length=LENGTH,
                  specimen="MJ1-028", group=0, identity=dict(zip(IDENTITY, TARGET)),
                  decoded_rows=0, windows=[], errors=[])
    reader = output = None
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: python -B decode.py TEMP_WITNESS.json")
        dest = Path(sys.argv[1]).resolve()
        if not dest.is_relative_to(Path(tempfile.gettempdir()).resolve()):
            raise ValueError("witness must be in temporary storage")
        if (platform.python_implementation() != "CPython" or sys.version_info[:3] != (3, 14, 7)
                or report["machine"].upper() != "AMD64" or pa.__version__ != "23.0.1"):
            raise ValueError("unsealed environment")
        output = dest.open("xb")
        reader = RangeReader(URL, length=LENGTH, max_requests=160, max_bytes=48 << 20,
                             max_read=8 << 20, max_range=1 << 20, cache_bytes=48 << 20)
        scan(reader, report, windows)
    except Exception as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
    finally:
        if reader is not None:
            report.update(requests=reader.requests, bytes_read=reader.bytes_read,
                          cache_hits=reader.cache_hits, audit=reader.audit)
            reader.close()
    try:
        report["windows"] = [summary(window) for window in windows]
        if output is not None:
            with output:
                data = json.dumps({"windows": windows}, separators=(",", ":"), allow_nan=False).encode()
                output.write(data)
            report["witness_sha256"] = sha256(data).hexdigest()
    except Exception as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
    report["passed"] = not report["errors"] and all(w["passed"] for w in report["windows"])
    print(json.dumps(report, indent=2, allow_nan=False, sort_keys=True))
    return int(not report["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
