"""Reconcile the three frozen forecast rules on three already read cells."""

import hashlib
import json
import math
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
MEMBERS = {
    "RW18": ("I-0050", 1441.57),
    "RW19": ("I-0052", 1517.42),
    "RW20": ("I-0053", 1496.70),
}
BASELINE = 1537.02
CHARGE_RW17 = 2.131262983333334
RESISTANCE = .100


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def archived_digest(iteration, cell):
    capture = ROOT / iteration / "runs" / "primary.stdout"
    records = [json.loads(line) for line in capture.read_bytes().splitlines()]
    member, = [r for r in records if r.get("member", "").endswith(f"/{cell}.mat")]
    return member["sha256"]


def compare(read):
    prior = runpy.run_path(str(ROOT / "I-0051" / "predict_duration.py"))
    measured = runpy.run_path(str(ROOT / "I-0048" / "check_trace.py"))
    model = runpy.run_path(str(ROOT / "I-0053" / "voltage_model.py"))
    model["fixture"]()
    errors = []

    def process(data, cell):
        source, recorded_duration = MEMBERS[cell]
        digest = hashlib.sha256(data).hexdigest()
        if digest != archived_digest(source, cell):
            raise ValueError(f"{cell} member hash differs from its capture")
        (prior_step, reference), power_step = prior["prior_capacity"](data)
        capacity = prior["charge"](reference)["charge_Ah"]
        curve = derive_curve(reference, model["np"])
        physical = model["duration"](*curve, RESISTANCE, .001)
        actual = measured["summarize"](data)
        if (actual["step"] != power_step or not actual["prediction_pass"]
                or not math.isclose(actual["duration_s"], recorded_duration, abs_tol=1e-8)):
            raise ValueError(f"{cell} does not match the archived assessment")
        predictions = [BASELINE, BASELINE * capacity / CHARGE_RW17, physical["time_s"]]
        signed = [p - recorded_duration if p is not None else None for p in predictions]
        absolute = [abs(e) if e is not None else None for e in signed]
        errors.append(absolute)
        return dict(cell=cell, prior_step=prior_step, power_step=power_step, earlier_Ah=capacity,
                    observed_s=recorded_duration, forecasts_s=predictions, signed_errors_s=signed,
                    absolute_errors_s=absolute, voltage_event=physical["event"],
                    voltage_gain_s=[e - absolute[-1] for e in absolute[:2]] if absolute[-1] is not None else None)

    for cell in MEMBERS:
        read(cell, process)
    if any(error[-1] is None for error in errors):
        emit(stage="aggregate", mean_absolute_errors_s=None, reason="at least one abstention")
    else:
        emit(stage="aggregate", mean_absolute_errors_s=[math.fsum(c) / len(c) for c in zip(*errors)])


def derive_curve(step, np):
    t, i, v = (np.asarray(step[name], dtype=float) for name in ("relativeTime", "current", "voltage"))
    amps = np.abs(i)
    increments = np.diff(t) * (amps[:-1] + amps[1:]) / 7200
    if np.any(increments <= 0):
        raise ValueError("Non-increasing charge coordinate")
    return np.concatenate(([0.], np.cumsum(increments))), v, amps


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
