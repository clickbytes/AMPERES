"""Transfer the frozen voltage shift from cell D to cell E."""

import hashlib
import json
from pathlib import Path
import runpy
import statistics


ROOT = Path(__file__).resolve().parents[1]
D_OFFSET = 0.08595685836205558


def main():
    intake = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))["main"]
    comparison = runpy.run_path(str(ROOT / "I-0033" / "compare.py"))
    catalogue = runpy.run_path(str(ROOT / "I-0031" / "match_directory.py"))

    def select_e(names):
        groups, faults = catalogue["group"](names)
        return {(1, "D"): groups[(1, "E")]}, faults

    def resolve_helpers(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "match_directory.py":
            helpers["group"] = select_e
        return helpers

    exports = []
    summarize = intake.__globals__["summarize"]

    def collect(data):
        summary = summarize(data)
        if any(summary["invalid"].values()) or summary["decreasing"] or summary["duplicates"]:
            raise ValueError("Selected CSV failed the schema or chronology check")
        exports.append(data)
        return summary

    # The isolated frozen intake supplies the existing range and ZIP checks.
    # Replace only the declared specimen selection and collect decoded bytes.
    intake.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve_helpers)})
    intake.__globals__["summarize"] = collect
    intake()
    if len(exports) != 2:
        raise ValueError("Cell E exports are incomplete")
    curves = [comparison["load"](data) for data in exports]
    metrics = comparison["metrics"]

    def evaluate(grid):
        voltages, temperatures = [], []
        for _, charge, volts, temp in curves:
            for series, output in ((volts, voltages), (temp, temperatures)):
                a = comparison["interpolate"](charge, series, grid)
                b = comparison["interpolate_sweep"](charge, series, grid)
                if max(abs(x - y) for x, y in zip(a, b)) > 1e-10:
                    raise ValueError("Interpolation methods disagree")
                output.append(a)
        return [v1 - v2 for v1, v2 in zip(*voltages)], temperatures

    assessment, temperatures = evaluate([i / 100 for i in range(75, 451)])
    baseline = metrics(assessment)
    frozen = metrics([v - D_OFFSET for v in assessment])
    reduction = baseline["mae_V"] - frozen["mae_V"]
    print(json.dumps(dict(stage="frozen_transfer", offset_V=D_OFFSET, baseline=baseline,
                          transferred=frozen, reduction_V=reduction, prediction_pass=reduction >= 0.010,
                          assessment_points=len(assessment),
                          mean_temperature_C=[statistics.fmean(s) for s in temperatures],
                          input_sha256=[hashlib.sha256(data).hexdigest() for data in exports])),
          flush=True)
    early, _ = evaluate([i / 100 for i in range(10, 51)])
    local_offset = statistics.median(early)
    print(json.dumps(dict(stage="secondary_refit", offset_V=local_offset,
                          adjusted=metrics([v - local_offset for v in assessment]))), flush=True)


if __name__ == "__main__":
    main()
