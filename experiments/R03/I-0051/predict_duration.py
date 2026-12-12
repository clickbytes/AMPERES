"""Use prior constant-current capacity to predict NASA power-discharge duration."""

import hashlib
import io
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parents[1]
PINNED = {
    "RW17": "964403b85f04cbe1f790a21b0a9f4be7dd2cbd04d4b00fd1e3fcb46559f88cce",
    "RW18": "ce59cde31ff33db108b25510ebdcb611ce26e169a7db1fb28fbfd9a027989c44",
}
BASELINE_S = 1537.02


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def prior_capacity(data):
    steps = loadmat(io.BytesIO(data), simplify_cells=True, variable_names=["data"])["data"]["step"]
    if isinstance(steps, np.ndarray):
        steps = steps.ravel().tolist()
    if not isinstance(steps, list):
        raise ValueError("Expected ordered step records")
    eligible_prior = None
    for index, step in enumerate(steps, 1):
        label = str(step.get("comment", "")).strip().lower()
        kind = str(step.get("type", "")).strip().upper()
        if label == "reference power discharge":
            if kind != "D" or eligible_prior is None:
                raise ValueError("First labelled power step lacks valid type or prior reference")
            return eligible_prior, index
        if label == "reference discharge" and kind == "D":
            eligible_prior = index, step
    raise ValueError("No exact reference power discharge label")


def charge(step):
    time, current, voltage = (
        np.asarray(step[key], dtype=float) for key in ("relativeTime", "current", "voltage")
    )
    if (time.ndim != 1 or len(time) < 2 or time.shape != current.shape or time.shape != voltage.shape
            or not all(np.isfinite(x).all() for x in (time, current, voltage))
            or np.any(voltage <= 0) or not np.any(current)
            or (np.any(current < 0) and np.any(current > 0))):
        raise ValueError("Invalid reference discharge channels")
    intervals = np.diff(time)
    if np.any(intervals <= 0):
        raise ValueError("Non-increasing reference timestamps")
    amps = np.abs(current)
    integral = float(np.sum(intervals * (amps[:-1] + amps[1:]) / 2))
    summed = math.fsum(
        (b - a) * (x + (y - x) / 2)
        for a, b, x, y in zip(time[:-1], time[1:], amps[:-1], amps[1:])
    )
    if not math.isclose(integral, summed, rel_tol=1e-12, abs_tol=1e-10):
        raise ValueError("Reference charge integrations disagree")
    return dict(charge_Ah=integral / 3600, time_s=[float(time[0]), float(time[-1])],
                endpoint_V=float(voltage[-1]), current_A=[float(min(current)), float(max(current))],
                rows=len(time), max_gap_s=float(max(intervals)))


def read(cell, on_member):
    name = f"RW_Skewed_High_Room_Temp_DataSet_2Post/data/Matlab/{cell}.mat"

    def resolve(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "check_trace.py":
            helpers["NAME"] = name
            helpers["summarize"] = lambda data: on_member(data, cell)
        return helpers

    runner = runpy.run_path(str(ROOT / "I-0049" / "retry.py"))["main"]
    runner.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    runner()


def main():
    measured = runpy.run_path(str(ROOT / "I-0048" / "check_trace.py"))["summarize"]
    references = {}

    def process(data, cell):
        digest = hashlib.sha256(data).hexdigest()
        if cell in PINNED and digest != PINNED[cell]:
            raise ValueError("Known member hash changed")
        (index, previous), target = prior_capacity(data)
        capacity = charge(previous)
        references[cell] = capacity["charge_Ah"]
        emit(stage="prior_capacity", cell=cell, prior_step=index, power_step=target, **capacity)
        scaled = BASELINE_S * references[cell] / references["RW17"]
        emit(stage="prediction_before_power_analysis", cell=cell, baseline_s=BASELINE_S, scaled_s=scaled,
             prospective_analysis=(cell == "RW19"))
        actual = measured(data)
        if actual["step"] != target:
            raise ValueError("Measurement decoder selected a different power step")
        baseline_error = abs(BASELINE_S - actual["duration_s"])
        scaled_error = abs(scaled - actual["duration_s"])
        return dict(stage="assessment", cell=cell, baseline_error_s=baseline_error,
                    scaled_error_s=scaled_error, gain_s=baseline_error-scaled_error,
                    forecast_prediction_pass=baseline_error-scaled_error >= 10, **actual)

    for cell in ("RW17", "RW18", "RW19"):
        read(cell, process)


if __name__ == "__main__":
    main()
