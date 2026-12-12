"""I-0021 offline auditor. Usage: python -B repeat.py WITNESS.json

The extract shares the primary PyArrow decoder. This audit checks the supplied
block and neighbours. Neither first occurrence in the unseen prefix nor source
byte provenance can be established from the witness alone.
"""

from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
import sys


KEY = ("dev_uid", "unit_id", "chl_id", "test_id")
TARGET = (240022, 6, 4, 2818574758)
LABELS = ("step_id", "step_type", "step_changecount", "Cycle [#]")
CLOCK = "Time [datetime]"
STEP = "StepTime [s]"
CURRENT, VOLTAGE, POWER, TEMPERATURE = CHANNELS = (
    "Current [A]", "Voltage [V]", "Power [W]", "Temperature [degC]"
)
FIELDS = KEY + ("seq_id",) + LABELS + (CLOCK, STEP) + CHANNELS
META_START = int(datetime(2021, 1, 18, 8, 24, 21, tzinfo=timezone.utc).timestamp()) * 1000


def matches(r):
    return (tuple(r[k] for k in KEY) == TARGET and r["step_id"] in (29, 30, 31, 32))


def number(x):
    if x is None:
        return None
    if type(x) not in (int, float) and x not in ("NaN", "Infinity", "-Infinity"):
        raise ValueError("Unexpected numeric representation")
    return float(x)


def finite(x):
    value = number(x)
    if value is None or not math.isfinite(value):
        return None
    return Fraction.from_float(value)


def starts_run(prev, curr):
    if any(prev[name] != curr[name] for name in KEY + LABELS):
        return True
    if prev[CLOCK] is None or curr[CLOCK] is None or curr[CLOCK] <= prev[CLOCK]:
        return True
    a, b = number(prev[STEP]), number(curr[STEP])
    return a is not None and b is not None and b < a


def summarize(values, nulls):
    valid = [v for v in values if v is not None]
    return dict(null=nulls, nonfinite=len(values)-nulls-len(valid), finite=len(valid),
                min=float(min(valid)) if valid else None,
                max=float(max(valid)) if valid else None,
                mean=float(sum(valid, Fraction(0)) / len(valid)) if valid else None)


def run_report(rows, left, right):
    first, last = rows[0], rows[-1]
    flags = {k: bytes(r[k] is None for r in rows) for k in FIELDS}
    null_hash = {k: sha256(mask).hexdigest() for k, mask in flags.items()}
    channels = {k: [finite(r[k]) for r in rows] for k in CHANNELS}
    stats = {k: summarize(values, sum(flags[k])) for k, values in channels.items()}
    triples = zip(channels[POWER], channels[VOLTAGE], channels[CURRENT])
    valid = [(p, v*i) for p, v, i in triples if None not in (p, v, i)]
    deltas = [b[CLOCK]-a[CLOCK] for a, b in zip(rows, rows[1:])]

    def max_abs(sign):
        return float(max(abs(p + sign*vi) for p, vi in valid)) if valid else None

    def elapsed(r):
        x = number(r[STEP])
        return str(r[STEP]) if x is not None and not math.isfinite(x) else x

    return {
        **{k: first[k] for k in KEY + LABELS}, "group": 0,
        "start_row": first["row"], "end_row": last["row"], "count": len(rows),
        "start_ms": first[CLOCK], "end_ms": last[CLOCK],
        "start_step_s": elapsed(first), "end_step_s": elapsed(last),
        "dt_min_ms": min(deltas, default=None), "dt_max_ms": max(deltas, default=None),
        "censored_before": left, "censored_after": right,
        "null_mask_sha256": null_hash, "stats": stats, "finite_triples": len(valid),
        "max_abs_p_minus_vi": max_abs(-1), "max_abs_p_plus_vi": max_abs(1),
    }


def audit(witness):
    rows = witness["rows"]
    before, after = witness["boundary_before"], witness["boundary_after"]
    left, right = witness["censored_before"], witness["censored_after"]
    if not isinstance(rows, list) or type(left) is not bool or type(right) is not bool:
        raise ValueError("Invalid witness structure")
    ordered = [r for r in (before, *rows, after) if r is not None]
    if len(ordered) > 16384:
        raise ValueError("Witness row cap exceeded")
    for r in ordered:
        if set(r) != {"row", *FIELDS}:
            raise ValueError("Unexpected witness columns")
        if type(r["row"]) is not int or not 0 <= r["row"] < 1048576:
            raise ValueError("Invalid physical row")
        if r[CLOCK] is not None and type(r[CLOCK]) is not int:
            raise ValueError("Expected integer UTC ms or null")
    if any(b["row"] != a["row"] + 1 for a, b in zip(ordered, ordered[1:])):
        raise ValueError("Witness rows not contiguous in source order")
    if any(not matches(r) for r in rows):
        raise ValueError("Row outside selected block")
    if any(matches(r) for r in (before, after) if r is not None):
        raise ValueError("Matching row omitted at boundary")
    if rows and ((before is None and not left) or (after is None and not right)):
        raise ValueError("Unobserved boundary marked complete")

    breaks = [i for i in range(1, len(rows)) if starts_run(rows[i-1], rows[i])]
    cuts = [0, *breaks, len(rows)]
    runs = [run_report(rows[a:b], left and a == 0, right and b == len(rows))
            for a, b in zip(cuts, cuts[1:]) if b > a]
    first = rows[0][CLOCK] if rows else None
    return dict(runs=runs, selected_rows=len(rows), censored_before=left,
                censored_after=right, shared_decoder="PyArrow",
                metadata_start_ms=META_START,
                first_minus_metadata_ms=None if first is None else first-META_START,
                finite_electrical_run=any(run["finite_triples"] > 0 for run in runs),
                normalization_verified=False, mode="unknown", ambient="unknown",
                A_verified=False, B_verified=False)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    result = audit(json.loads(raw))
    result["witness_sha256"] = sha256(raw).hexdigest()
    print(json.dumps(result, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
