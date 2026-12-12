"""I-0024 independent signed quadrature of the temporary JSON witness."""

from fractions import Fraction as F
from hashlib import sha256
import json
import math
from pathlib import Path
import sys


WINDOWS = ((349496, 352384), (356931, 359819))


def exact(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("Missing or nonfinite channel")
    return F.from_float(float(value))


def trapezoid(times, power):
    # Accumulate signed power times integer elapsed seconds, then convert.
    area_twice = sum((times[i] - times[i-1]) * (power[i] + power[i-1])
                     for i in range(1, len(times)))
    return area_twice / 7200


def trend(values):
    changes = [(b > a) - (b < a) for a, b in zip(values, values[1:])]
    return dict(up=changes.count(1), down=changes.count(-1), flat=changes.count(0))


def analyze(window, start, end):
    rows = window.get("rows", [])
    result = dict(start_row=start, end_row=end, count=len(rows), status="unresolved",
                  utc_span_s=None, step_span_s=None, utc_Wh=None, step_Wh=None,
                  delta_Wh=None, relative_mag_error=None, passed=None)
    if len(rows) != end - start + 1:
        result["reason"] = window.get("reason") or "Unexpected sample count"
        return result
    try:
        stamps, steps, power, energy = [], [], [], []
        for i, row in enumerate(rows):
            if type(row["row"]) is not int or row["row"] != start + i:
                raise ValueError("Wrong physical row or order")
            t = row["time_ms"]
            if type(t) is not int or (i and t - stamps[-1] != 1000):
                raise ValueError("Invalid UTC clock")
            stamps.append(t)
            step = exact(row["step_s"])
            if step != i + 1:
                raise ValueError("Invalid step clock")
            steps.append(int(step))
            power.append(exact(row["power_W"]))
            energy.append(exact(row["energy_Wh"]))
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        result["reason"] = str(exc)
        return result

    elapsed = [(t - stamps[0]) // 1000 for t in stamps]
    utc = trapezoid(elapsed, power)
    step = trapezoid(steps, power)
    delta = energy[-1] - energy[0]
    result.update(start_ms=stamps[0], end_ms=stamps[-1],
                  utc_span_s=elapsed[-1], step_span_s=steps[-1]-steps[0],
                  utc_Wh=float(utc), step_Wh=float(step), delta_Wh=float(delta),
                  energy_trend=trend(energy), power_trend=trend(power))
    if not utc:
        result["reason"] = "Zero integral prevents relative comparison"
        return result
    error = abs(abs(delta) - abs(utc)) / abs(utc)
    clocks_ok = abs(utc - step) <= F("1e-10")
    magnitude_ok = error <= F("0.005")
    result.update(status="resolved", relative_mag_error=float(error),
                  opposite_signs=delta * utc < 0, clocks_ok=clocks_ok,
                  magnitude_ok=magnitude_ok, passed=clocks_ok and magnitude_ok)
    return result


def main():
    raw = Path(sys.argv[1]).read_bytes()
    entries = json.loads(raw)["windows"]
    reports = []
    for start, end in WINDOWS:
        found = [w for w in entries if (w.get("start_row"), w.get("end_row")) == (start, end)]
        window = found[0] if len(found) == 1 else {"reason": "Missing or duplicate window"}
        reports.append(analyze(window, start, end))
    passed = len(entries) == len(WINDOWS) and all(w["passed"] is True for w in reports)
    print(json.dumps(dict(windows=reports, passed=passed, witness_sha256=sha256(raw).hexdigest(),
                          shared_decoder="PyArrow"), sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
