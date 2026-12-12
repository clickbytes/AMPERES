"""Compare observed resting voltages in the predeclared pulse export."""

import csv
import io
import itertools
import json
import math
from pathlib import Path
import runpy
import statistics


ROOT = Path(__file__).resolve().parents[1]


def classify(current):
    if abs(current) <= 5:
        return "rest"
    if current <= -2000:
        return "discharge"
    return "other"


def assess(rows):
    states = [classify(current) for _, current, _, _ in rows]
    segments = []
    start = 0
    for state, group in itertools.groupby(states):
        stop = start + sum(1 for _ in group)
        if state == "rest" and start and states[start - 1] == "discharge":
            segments.append((start, stop))
        start = stop
    flags = [state == "rest" for state in states]
    edges = [i for i in range(len(flags) + 1)
             if (flags[i - 1] if i else False) != (flags[i] if i < len(flags) else False)]
    independent = [(a, b) for a, b in zip(edges[::2], edges[1::2])
                   if a > 0 and rows[a - 1][1] <= -2000]
    if independent != segments:
        raise ValueError("Rest boundaries disagree")

    responses = []
    for start, stop in segments:
        t0, _, v0, _ = rows[start]
        t_prev, _, v_prev, _ = rows[start - 1]
        gap = t0 - t_prev
        early = [row for row in rows[start:stop] if 2 <= row[0] - t0 <= 10]
        late = [row for row in rows[start:stop] if 300 <= row[0] - t0 <= 600]
        reason = "transition_gap" if gap > 5 else "missing_window" if not (early and late) else None
        result = dict(start_row=start + 1, stop_row=stop, rest_s=rows[stop - 1][0] - t0,
                      transition_gap_s=gap, sampled_change_V=v0 - v_prev,
                      early_points=len(early), late_points=len(late), exclusion=reason)
        if reason is None:
            result.update(
                late_minus_early_V=statistics.median(r[2] for r in late) - statistics.median(r[2] for r in early),
                late_minus_early_temperature_C=statistics.median(r[3] for r in late) - statistics.median(r[3] for r in early),
            )
        responses.append(result)
    shifts = [r["late_minus_early_V"] for r in responses if r["exclusion"] is None]
    median_shift = statistics.median(shifts) if shifts else None
    return dict(rows=len(rows), eligible=len(shifts), median_shift_V=median_shift, segments=responses,
                prediction_pass=len(shifts) >= 3 and median_shift >= 0.005)


def main():
    intake = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))["main"]
    catalogue = runpy.run_path(str(ROOT / "I-0031" / "match_directory.py"))

    def select_gitt(names):
        grouped, faults = catalogue["group"](names)
        path, = [name for name in grouped[(1, "D")]["gitt_discharge"] if "25-pulse" in name.rsplit("/", 1)[-1]]
        return {(1, "D"): {"gitt": [path]}}, faults

    def resolve_helpers(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "match_directory.py":
            helpers["group"] = select_gitt
        return helpers

    def summarize(data):
        records = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
        keys = ("Time (s)", "Current (mA)", "Voltage (V)", "Temperature (degC)")
        rows = [tuple(float(record[key]) for key in keys) for record in records]
        if not rows or any(not all(map(math.isfinite, row)) for row in rows):
            raise ValueError("Missing or non-finite pulse data")
        if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
            raise ValueError("Pulse times are not strictly increasing")
        return assess(rows)

    # Reuse the frozen intake while substituting a one-item outer selection.
    # The iteration below binds the two pre-existing labels to one actual
    # catalogue lookup and exits inside the second iteration before any read.
    class Selection(dict):
        def __getitem__(self, label):
            if label == "0.5c":
                raise SelectionComplete
            return super().__getitem__("gitt")

    class SelectionComplete(Exception):
        pass

    def resolve_single(path):
        helpers = resolve_helpers(path)
        if Path(path).name == "match_directory.py":
            def wrap(names):
                groups, faults = select_gitt(names)
                return {(1, "D"): Selection(groups[(1, "D")])}, faults
            helpers["group"] = wrap
        return helpers

    intake.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve_single)})
    intake.__globals__["summarize"] = summarize
    try:
        intake()
    except SelectionComplete:
        print(json.dumps({"selected_entry_count": 1}), flush=True)


if __name__ == "__main__":
    main()
