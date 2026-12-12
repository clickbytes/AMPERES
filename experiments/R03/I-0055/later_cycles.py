"""Score the fixed forecasts on the sixth power reference of each specimen."""

import hashlib
import io
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parents[1]
FIRST = {
    "RW18": (1441.57, 2.120722925),
    "RW19": (1517.42, 2.132016666666667),
    "RW20": (1496.70, 2.1292125),
}


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def select(steps):
    previous_reference = None
    last_power_index = 0
    power_count = 0
    for index, step in enumerate(steps, start=1):
        label = str(step.get("comment", "")).strip().lower()
        kind = str(step.get("type", "")).strip().upper()
        if label == "reference discharge":
            previous_reference = index, kind, step
        if label == "reference power discharge":
            power_count += 1
            if power_count == 6:
                if (kind != "D" or previous_reference is None
                        or previous_reference[1] != "D" or previous_reference[0] <= last_power_index):
                    raise ValueError("Invalid pairing between fifth and sixth power steps")
                return previous_reference[0], previous_reference[2], index, step
            last_power_index = index
    raise ValueError("Fewer than six exact power-reference labels")


def observe(step):
    time, current, voltage = [
        np.asarray(step[name], dtype=float) for name in ("relativeTime", "current", "voltage")
    ]
    if (time.ndim != 1 or len(time) < 2 or time.shape != current.shape or time.shape != voltage.shape
            or not all(np.isfinite(a).all() for a in (time, current, voltage))
            or np.any(voltage <= 0) or not np.any(current)
            or (np.any(current < 0) and np.any(current > 0)) or np.any(np.diff(time) <= 0)):
        raise ValueError("Invalid measured power channels")
    temp = np.asarray(step.get("temperature", []), dtype=float).reshape(-1)
    temp_valid = len(temp) == len(time) and np.isfinite(temp).all() and np.all(temp >= -273.15)
    power = voltage * np.abs(current)
    median = float(np.median(power))
    return dict(observed_s=float(time[-1] - time[0]), rows=len(time),
                median_power_W=median, power_valid=abs(median - 15) <= .75,
                temperature_valid=bool(temp_valid),
                valid_temperature_range_C=[float(min(temp)), float(max(temp))] if temp_valid else None,
                max_gap_s=float(max(np.diff(time))), endpoint_V=float(voltage[-1]))


def compare(read):
    prior = runpy.run_path(str(ROOT / "I-0051" / "predict_duration.py"))
    common = runpy.run_path(str(ROOT / "I-0054" / "compare_frozen.py"))
    model = runpy.run_path(str(ROOT / "I-0053" / "voltage_model.py"))
    model["fixture"]()
    errors = []

    def process(data, cell):
        source, _ = common["MEMBERS"][cell]
        if hashlib.sha256(data).hexdigest() != common["archived_digest"](source, cell):
            raise ValueError("Previously verified member hash changed")
        try:
            steps = loadmat(io.BytesIO(data), simplify_cells=True, variable_names=["data"])["data"]["step"]
            ref_index, ref, power_index, power = select(steps)
            measured_ref = prior["charge"](ref)
            first_duration, first_charge = FIRST[cell]
            mapped = model["duration"](*common["derive_curve"](ref, np), .100, .001)
            predictions = [first_duration, first_duration * measured_ref["charge_Ah"] / first_charge,
                           mapped["time_s"], 1537.02]
            emit(stage="prediction_before_power_values", cell=cell, prior_step=ref_index,
                 power_step=power_index, prior_charge_Ah=measured_ref["charge_Ah"],
                 prior_max_gap_s=measured_ref["max_gap_s"], forecasts_s=predictions, model_event=mapped["event"])
            actual = observe(power)
            if not actual["power_valid"] or mapped["time_s"] is None:
                return dict(stage="incomplete", cell=cell, **actual)
            signed = [estimate - actual["observed_s"] for estimate in predictions]
            absolute = list(map(abs, signed))
            errors.append(absolute)
            return dict(stage="assessment", cell=cell, signed_errors_s=signed, absolute_errors_s=absolute, **actual)
        except (ValueError, KeyError) as exc:
            return dict(stage="incomplete", cell=cell, reason=str(exc))

    for cell in FIRST:
        read(cell, process)
    if len(errors) != len(FIRST):
        emit(stage="aggregate", completed=len(errors), mae_s=None, prediction_pass=False)
        return
    mae = [math.fsum(series) / len(series) for series in zip(*errors)]
    gains = [value - mae[2] for value in mae[:2]]
    emit(stage="aggregate", completed=len(errors), mae_s=mae, gains_s=gains,
         prediction_pass=min(gains) >= 5)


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
