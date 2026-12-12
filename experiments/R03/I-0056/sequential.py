"""Fit on one power reference and predict the following reference."""

import hashlib
import io
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parents[1]


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def seventh_pair(steps):
    previous_reference = None
    last_power_index = 0
    count = 0
    for index, step in enumerate(steps, start=1):
        comment = str(step.get("comment", "")).strip().lower()
        kind = str(step.get("type", "")).strip().upper()
        if comment == "reference discharge":
            previous_reference = index, kind, step
        if comment == "reference power discharge":
            count += 1
            if count == 7:
                if (kind != "D" or previous_reference is None
                        or previous_reference[1] != "D" or previous_reference[0] <= last_power_index):
                    raise ValueError("Invalid pairing between sixth and seventh power steps")
                return previous_reference[0], previous_reference[2], index, step
            last_power_index = index
    raise ValueError("Fewer than seven exact power-reference labels")


def calibrate(curve, target, loaded):
    x, ref, amps = curve
    q, volts, _ = target
    grid = np.arange(10, 61) / 100
    if grid[-1] > min(x[-1], q[-1]):
        raise ValueError("Insufficient calibration charge support")
    reference = np.interp(grid, x, ref)
    current = np.interp(grid, x, amps)
    observed = np.interp(grid, q, volts)
    candidates = []
    for index in range(201):
        resistance = index / 1000
        estimate, discriminant = loaded(reference, current, resistance)
        if np.all(discriminant >= 0):
            candidates.append((float(np.sum((estimate - observed) ** 2)), resistance))
    if not candidates:
        raise ValueError("No feasible calibration grid point")
    return min(candidates)


def compare(read):
    common = runpy.run_path(str(ROOT / "I-0054" / "compare_frozen.py"))
    series = runpy.run_path(str(ROOT / "I-0055" / "later_cycles.py"))
    model = runpy.run_path(str(ROOT / "I-0053" / "voltage_model.py"))
    curve = common["derive_curve"]
    prior = runpy.run_path(str(ROOT / "I-0051" / "predict_duration.py"))
    model["fixture"]()
    errors = []

    def process(data, cell):
        source, _ = common["MEMBERS"][cell]
        if hashlib.sha256(data).hexdigest() != common["archived_digest"](source, cell):
            raise ValueError("Previously verified member hash changed")
        try:
            steps = loadmat(io.BytesIO(data), simplify_cells=True, variable_names=["data"])["data"]["step"]
            ref6, step6ref, pow6, step6 = series["select"](steps)
            ref7, step7ref, pow7, step7 = seventh_pair(steps)
            q6 = prior["charge"](step6ref)["charge_Ah"]
            q7 = prior["charge"](step7ref)["charge_Ah"]
            observed6 = series["observe"](step6)
            if not observed6["power_valid"]:
                raise ValueError("Sixth step does not verify its power programme")
            fit_error, fitted = calibrate(curve(step6ref, np), curve(step6, np), model["loaded_voltage"])
            reference = curve(step7ref, np)
            next_times = []
            events = []
            for value in (fitted, .100):
                coarse, fine = [model["duration"](*reference, value, h) for h in (.002, .001)]
                if coarse["event"] != fine["event"]:
                    raise ValueError("Grid refinement changed event type")
                if fine["time_s"] is not None and abs(coarse["time_s"] - fine["time_s"]) > 1:
                    raise ValueError("Duration integration did not converge")
                next_times.append(fine["time_s"])
                events.append(fine["event"])
            persist = observed6["observed_s"]
            forecasts = [*next_times, persist, persist * q7 / q6]
            emit(stage="forecast_before_target_values", cell=cell, selected_steps=[ref6, pow6, ref7, pow7],
                 fitted_R_ohm=fitted, fitted_on_boundary=fitted in (0, .200), training_sse_V2=fit_error,
                 charge_Ah=[q6, q7], forecasts_s=forecasts, events=events)
            actual = series["observe"](step7)
            if not actual["power_valid"] or None in forecasts:
                return dict(stage="incomplete", cell=cell, **actual)
            signed = [estimate - actual["observed_s"] for estimate in forecasts]
            absolute = list(map(abs, signed))
            errors.append(absolute)
            return dict(stage="assessment", cell=cell, signed_errors_s=signed, absolute_errors_s=absolute, **actual)
        except (ValueError, KeyError) as exc:
            return dict(stage="incomplete", cell=cell, reason=str(exc))

    for cell in common["MEMBERS"]:
        read(cell, process)
    mae = [math.fsum(x) / len(x) for x in zip(*errors)] if len(errors) == 3 else None
    gains = [mae[index] - mae[0] for index in (1, 2)] if mae else None
    emit(stage="aggregate", completed=len(errors), mae_s=mae, gains_s=gains,
         prediction_pass=bool(gains and min(gains) >= 5))


def main():
    shared = runpy.run_path(str(ROOT / "I-0052" / "shared_archive.py"))["main"]

    def dispatch(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "predict_duration.py":
            helpers["main"] = forecast
        return helpers

    def forecast():
        compare(forecast.__globals__["read"])

    shared.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(dispatch)})
    shared()


if __name__ == "__main__":
    main()
