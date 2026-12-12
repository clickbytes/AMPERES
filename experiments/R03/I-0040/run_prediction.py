"""Fit on D and score the same predictors on the previously unread F export."""

import hashlib
import json
from pathlib import Path
import runpy

from loaded_pulses import extract, parse
from pulse_models import fit, score, synthetic_check


ROOT = Path(__file__).resolve().parents[1]
D_HASH = "b458f129f74bdf92f6073e5360869036367f089e593fd0e23ecc8f27ef02d56d"


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def read(cell):
    expected = ("Battery Degradation Data/Timeseries Data from RPTs/0-30% SoC/GITT Voltage Curves/"
                f"cell {cell}/Expt 1 - cell {cell} - RPT0 - 25-pulse GITT 0.5C discharge data.csv")
    collected = []

    def collect(data, _):
        digest = hashlib.sha256(data).hexdigest()
        if cell == "D" and digest != D_HASH:
            raise ValueError("Calibration entry differs from captured D input")
        rows = parse(data)
        samples, diagnostics = extract(rows)
        collected.extend(samples)
        emit(cell=cell, hash=digest, rows=len(rows), eligible=len(samples), pulses=diagnostics,
             temperature_C=[min(r[3] for r in rows), max(r[3] for r in rows)])
        if len(samples) < 10:
            raise ValueError(f"{cell} fewer than ten qualifying pulses")
        return {"cell": cell, "eligible": len(samples)}

    def resolve(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "fit_rest.py":
            helpers["compare"] = collect
        return helpers

    runner = runpy.run_path(str(ROOT / "I-0037" / "retry.py"))["main"]
    runner.__globals__["NAME"] = expected
    runner.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    runner()
    return collected


def main():
    synthetic_check()
    train = read("D")
    static, dynamic, tau = fit([point for _, pulse in train for point in pulse])
    emit(stage="fitted_D", static=static, dynamic=dynamic, tau_s=tau, tau_at_boundary=tau in (10, 1280))
    test = read("F")
    results = [dict(pulse=index, static=score(pulse, static, None), dynamic=score(pulse, dynamic, tau))
               for index, pulse in test]
    points = [point for _, pulse in test for point in pulse]
    base = score(points, static, None)
    extended = score(points, dynamic, tau)
    gain = base["mae_V"] - extended["mae_V"]
    emit(stage="held_out_F", static=base, dynamic=extended, gain_V=gain, prediction_pass=gain >= 0.005,
         points=len(points), improved_pulses=sum(r["dynamic"]["mae_V"] < r["static"]["mae_V"] for r in results),
         pulses=results)


if __name__ == "__main__":
    main()
