"""Score the fixed I-0037 parameters on the predeclared cell E export."""

import csv
import io
import math
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
NAME = ("Battery Degradation Data/Timeseries Data from RPTs/0-30% SoC/GITT Voltage Curves/"
        "cell E/Expt 1 - cell E - RPT0 - 25-pulse GITT 0.5C discharge data.csv")
AMPLITUDE = 0.03259199685606811
TAU = 80
TEMPERATURE_SLOPE = -0.015374637964424377


def errors(trace, predictor):
    return {
        "static": [-voltage for _, voltage, _ in trace],
        "exponential": [AMPLITUDE * predictor(time, TAU) - voltage for time, voltage, _ in trace],
        "temperature": [TEMPERATURE_SLOPE * temp - voltage for _, voltage, temp in trace],
    }


def compare(data, assess, fixed):
    source = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    keys = ("Time (s)", "Current (mA)", "Voltage (V)", "Temperature (degC)")
    rows = [tuple(float(record[key]) for key in keys) for record in source]
    if not rows or any(not all(map(math.isfinite, row)) for row in rows):
        raise ValueError("Invalid pulse data")
    if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("Time is not strictly increasing")
    rests = [s for s in assess(rows)["segments"] if s["exclusion"] is None]
    if len(rests) != 25:
        raise ValueError("Expected 25 eligible rest segments")
    aggregate = {"static": [], "exponential": [], "temperature": []}
    segments, gaps = [], []
    metrics = fixed["metrics"]
    for index, rest in enumerate(rests, 1):
        trace, gap = fixed["interpolate_rest"](rows[rest["start_row"] - 1:rest["stop_row"]])
        gaps.append(gap)
        err = errors(trace, fixed["predictor"])
        segments.append(dict(segment=index, metrics={name: metrics(e) for name, e in err.items()}))
        for name in aggregate:
            aggregate[name].extend(err[name])
    total = {name: metrics(e) for name, e in aggregate.items()}
    gain = total["static"]["mae_V"] - total["exponential"]["mae_V"]
    return dict(metrics=total, gain_V=gain, prediction_pass=gain >= 0.005, segments=segments,
                test_points=len(aggregate["static"]), max_interpolation_gap_s=max(gaps),
                recorded_temperature_C=[min(row[3] for row in rows), max(row[3] for row in rows)],
                improved_segments={name: sum(s["metrics"][name]["mae_V"] < s["metrics"]["static"]["mae_V"]
                                             for s in segments) for name in ("exponential", "temperature")})


def main():
    frozen = runpy.run_path(str(ROOT / "I-0036" / "fit_rest.py"))
    predict = frozen["predictor"]
    exact = [(t, AMPLITUDE * predict(t, TAU), 0.0) for t in range(20, 601, 10)]
    fixture = errors(exact, predict)
    if any(fixture["exponential"]) or not all(v < 0 for v in fixture["static"]):
        raise ValueError("Frozen predictor failed the analytic fixture")

    def resolve(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "fit_rest.py":
            helpers["compare"] = lambda data, assess: compare(data, assess, frozen)
        return helpers

    # The direct member reader exposes the selected name and its result sink
    # in this isolated invocation. Everything before the sink verifies bytes.
    runner = runpy.run_path(str(ROOT / "I-0037" / "retry.py"))["main"]
    runner.__globals__["NAME"] = NAME
    runner.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    runner()


if __name__ == "__main__":
    main()
