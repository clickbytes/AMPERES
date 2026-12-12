"""Verify one NASA MATLAB member and compute two terminal work estimates."""

import hashlib
import io
import json
import math
from pathlib import Path
import runpy

import numpy as np
import scipy
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parents[1]
NAME = "RW_Skewed_High_Room_Temp_DataSet_2Post/data/Matlab/RW17.mat"


def integrate(time, voltage, current):
    dt = np.diff(time)
    if np.any(dt <= 0):
        raise ValueError("Timestamps are not strictly increasing")
    power = voltage * current
    trapezoid = float(np.sum(dt * (power[1:] + power[:-1]) / 2))
    # The product of two linear interpolants is quadratic. Simpson's
    # per-interval expression integrates that quadratic exactly.
    midpoint = (voltage[:-1] + voltage[1:]) * (current[:-1] + current[1:]) / 4
    linear_product = float(np.sum(dt * (power[:-1] + 4 * midpoint + power[1:]) / 6))
    return trapezoid, linear_product


def summarize(data):
    document = loadmat(io.BytesIO(data), simplify_cells=True, variable_names=["data"])
    root = document.get("data")
    if not isinstance(root, dict) or "step" not in root:
        raise ValueError("Missing MATLAB data.step structure")
    steps = root["step"]
    if isinstance(steps, np.ndarray):
        steps = steps.ravel().tolist()
    if not isinstance(steps, list):
        raise ValueError("Expected a sequence of step structures")
    selected = [(index, step) for index, step in enumerate(steps, 1)
                if isinstance(step, dict) and str(step.get("comment", "")).strip().lower() == "reference power discharge"]
    print(json.dumps(dict(steps=len(steps), matching_steps=len(selected))), flush=True)
    if not selected:
        raise ValueError("No exact reference power discharge label")
    index, first = selected[0]
    if str(first.get("type", "")).strip().upper() != "D":
        raise ValueError("First labelled step lacks discharge type")

    def vector(channel):
        values = np.asarray(first[channel], dtype=float)
        if values.ndim != 1 or len(values) < 2 or not np.isfinite(values).all():
            raise ValueError(f"Invalid numerical vector {channel}")
        return values

    time, volt, amps = (vector(key) for key in ("relativeTime", "voltage", "current"))
    if not len(time) == len(volt) == len(amps) or not np.all(volt > 0):
        raise ValueError("Incompatible sample shapes or nonpositive voltage")
    changes = np.diff(time)
    print(json.dumps(dict(step=index, rows=len(time), duplicate_edges=int(np.sum(changes == 0)),
                          decreasing_edges=int(np.sum(changes < 0)))), flush=True)
    if np.any(amps < 0) and np.any(amps > 0) or not np.any(amps):
        raise ValueError("Mixed or absent discharge current sign")
    power = volt * np.abs(amps)
    trap, product = integrate(time, volt, np.abs(amps))
    temp = np.asarray(first.get("temperature", []), dtype=float).reshape(-1)
    median = float(np.median(power))
    return dict(step=index, time_s=[float(time[0]), float(time[-1])],
                duration_s=float(time[-1] - time[0]), max_gap_s=float(max(changes)),
                current_A=[float(min(amps)), float(max(amps))],
                voltage_V=[float(min(volt)), float(max(volt))], endpoint_voltage_V=float(volt[-1]),
                temperature_rows=len(temp),
                temperature_C=[float(min(temp)), float(max(temp))] if len(temp) and np.isfinite(temp).all() else None,
                power_W=[float(min(power)), median, float(max(power))],
                peak_deviation_W=float(max(abs(power - 15))),
                integral_trap_J=trap, integral_linear_product_J=product,
                integral_difference_J=trap-product, trap_Wh=trap/3600,
                prediction_pass=abs(median - 15) <= .75)


def main():
    axis = np.array([0., 1.])
    trapezoid, work = integrate(axis, axis + 1, axis + 1)
    if not math.isclose(work, 7/3) or trapezoid != 2.5:
        raise ValueError("Quadratic product fixture failed")
    print(json.dumps(dict(numpy=np.__version__, scipy=scipy.__version__)), flush=True)
    prepared = runpy.run_path(str(ROOT / "I-0047" / "read_instructions.py"))["main"]

    class MeasurementReadComplete(Exception):
        pass

    def resolve(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "intake.py":
            decode = helpers["decode"]
            decode.__globals__["MAX_OUTPUT"] = 128 << 20

            def extract(info, header, payload):
                data = decode(info, header, payload)
                print(json.dumps(dict(path=info.filename, decoded_bytes=len(data),
                                      sha256=hashlib.sha256(data).hexdigest())), flush=True)
                print(json.dumps(summarize(data), sort_keys=True), flush=True)
                raise MeasurementReadComplete

            helpers["decode"] = extract
        return helpers

    prepared.__globals__["FILENAME"] = NAME
    prepared.__globals__["BUDGET"] = 32 << 20
    prepared.__globals__["DOC_CAP"] = 128 << 20
    prepared.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    try:
        prepared()
    except MeasurementReadComplete:
        return
    raise ValueError("Measurement analysis was not reached")


if __name__ == "__main__":
    main()
