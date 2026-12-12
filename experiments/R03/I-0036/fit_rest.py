"""Fit the declared resting-voltage models and score later pulse rests."""

from bisect import bisect_left
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
PIN = "b458f129f74bdf92f6073e5360869036367f089e593fd0e23ecc8f27ef02d56d"
GRID = list(range(10, 601, 10))
TAUS = (10, 20, 40, 80, 160, 320, 640, 1280)


def predictor(t, tau):
    return -math.expm1(-(t - 10) / tau)


def coefficient(x, y, nonnegative=False):
    power = math.fsum(v * v for v in x)
    if not power:
        raise ValueError("Degenerate model predictor")
    answer = math.fsum(a * b for a, b in zip(x, y)) / power
    return max(0, answer) if nonnegative else answer


def choose_exponential(times, volts):
    attempts = []
    for tau in TAUS:
        feature = [predictor(t, tau) for t in times]
        amplitude = coefficient(feature, volts, nonnegative=True)
        error = math.fsum((amplitude * x - y) ** 2 for x, y in zip(feature, volts))
        attempts.append((error, tau, amplitude))
    _, tau, amplitude = min(attempts)
    return tau, amplitude


def metrics(errors):
    n = len(errors)
    return dict(mae_V=math.fsum(map(abs, errors)) / n,
                rmse_V=math.sqrt(math.fsum(e * e for e in errors) / n),
                bias_V=math.fsum(errors) / n)


def interpolate_rest(rows):
    t0 = rows[0][0]
    elapsed = [row[0] - t0 for row in rows]
    values = []
    gaps = []
    for target in GRID:
        upper = bisect_left(elapsed, target)
        if upper >= len(rows):
            raise ValueError("Rest does not cover the fixed time grid")
        if elapsed[upper] == target:
            values.append(rows[upper][2:])
            gaps.append(0)
            continue
        lower = upper - 1
        gap = elapsed[upper] - elapsed[lower]
        if gap > 5:
            raise ValueError(f"Rest interpolation requires {gap:.6g} s bracket at {target} s")
        fraction = (target - elapsed[lower]) / gap
        values.append(tuple(a + fraction * (b - a) for a, b in zip(rows[lower][2:], rows[upper][2:])))
        gaps.append(gap)
    v0, temp0 = values[0]
    return [(t, v - v0, temp - temp0) for t, (v, temp) in zip(GRID[1:], values[1:])], max(gaps)


def compare(data, assess):
    if hashlib.sha256(data).hexdigest() != PIN:
        raise ValueError("Pulse CSV hash differs from I-0035")
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    keys = ("Time (s)", "Current (mA)", "Voltage (V)", "Temperature (degC)")
    rows = [tuple(float(record[key]) for key in keys) for record in reader]
    if not rows or any(not all(map(math.isfinite, row)) for row in rows):
        raise ValueError("Missing or non-finite pulse data")
    if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("Pulse times are not strictly increasing")
    rests = [s for s in assess(rows)["segments"] if s["exclusion"] is None]
    if len(rests) != 25:
        raise ValueError("Expected 25 eligible rest segments")
    traces, gaps = zip(*(interpolate_rest(rows[s["start_row"] - 1:s["stop_row"]]) for s in rests))
    train_t, train_v, train_temp = zip(*(point for trace in traces[:12] for point in trace))
    tau, amplitude = choose_exponential(train_t, train_v)
    features = [1 - math.exp(-(time - 10) / tau) for time in train_t]
    check = max(0, sum(f * y for f, y in zip(features, train_v)) / sum(f * f for f in features))
    if abs(amplitude - check) > 1e-10:
        raise ValueError("Independent amplitude calculation disagrees")
    slope = coefficient(train_temp, train_v)
    aggregate = {"static": [], "exponential": [], "temperature": []}
    segments = []
    for index, trace in enumerate(traces[12:], start=13):
        errors = {name: [] for name in aggregate}
        for time, voltage, temp in trace:
            errors["static"].append(-voltage)
            errors["exponential"].append(amplitude * predictor(time, tau) - voltage)
            errors["temperature"].append(slope * temp - voltage)
        for name in aggregate:
            aggregate[name].extend(errors[name])
        segments.append(dict(segment=index, metrics={name: metrics(e) for name, e in errors.items()}))
    total = {name: metrics(e) for name, e in aggregate.items()}
    gain = total["static"]["mae_V"] - total["exponential"]["mae_V"]
    return dict(tau_s=tau, amplitude_V=amplitude, tau_on_boundary=tau in (TAUS[0], TAUS[-1]),
                temperature_slope_V_per_C=slope, max_interpolation_gap_s=max(gaps),
                recorded_temperature_C=[min(row[3] for row in rows), max(row[3] for row in rows)],
                gain_V=gain, prediction_pass=gain >= 0.005, test_points=len(aggregate["static"]),
                improved_segments={name: sum(s["metrics"][name]["mae_V"] < s["metrics"]["static"]["mae_V"]
                                             for s in segments) for name in ("exponential", "temperature")},
                metrics=total, segments=segments)


def main():
    times = list(range(20, 601, 10))
    tau, amplitude = choose_exponential(times, [0.09 * predictor(t, 80) for t in times])
    if tau != 80 or abs(amplitude - 0.09) > 1e-12:
        raise ValueError("Synthetic relaxation identification failed")
    pulse = runpy.run_path(str(ROOT / "I-0035" / "relaxation.py"))
    intake = pulse["main"]
    assess = pulse["assess"]

    def compare_rows(rows):
        # The I-0035 parser performs chronology validation and identifies the
        # selected ZIP entry. This callback is installed through the reader
        # hook below to retain the original decoded-byte hash check as well.
        return assess(rows)

    def dispatch_previous(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "intake.py":
            frozen = helpers["main"]

            def with_model():
                summarize = frozen.__globals__["summarize"]

                def both(data):
                    diagnostics = summarize(data)
                    result = compare(data, compare_rows)
                    print(json.dumps({"model_comparison": result}, sort_keys=True), flush=True)
                    return {key: value for key, value in diagnostics.items() if key != "segments"}

                frozen.__globals__["summarize"] = both
                frozen()
            helpers["main"] = with_model
        return helpers

    # Keep the byte retrieval and one-entry selection from I-0035. Its own
    # summary sink is assigned just before the frozen intake is invoked.
    intake.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(dispatch_previous)})
    intake()


if __name__ == "__main__":
    main()
