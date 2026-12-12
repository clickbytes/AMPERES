"""Fit on RW17 and evaluate the frozen loaded-voltage map on RW20."""

import hashlib
import io
from pathlib import Path
import runpy

import numpy as np
from scipy.io import loadmat

from voltage_model import duration, fit_resistance, fixture


ROOT = Path(__file__).resolve().parents[1]


def curve(step):
    time, current, voltage = (
        np.asarray(step[name], dtype=float) for name in ("relativeTime", "current", "voltage")
    )
    if (time.ndim != 1 or len(time) < 2 or time.shape != current.shape or time.shape != voltage.shape
            or not all(np.isfinite(a).all() for a in (time, current, voltage))
            or np.any(voltage <= 0) or (np.any(current < 0) and np.any(current > 0))):
        raise ValueError("Invalid measured curve")
    current = np.abs(current)
    increments = np.diff(time) * (current[:-1] + current[1:]) / 7200
    if np.any(np.diff(time) <= 0) or np.any(increments <= 0):
        raise ValueError("Non-increasing time or discharged charge")
    return np.concatenate(([0.], np.cumsum(increments))), voltage, current


def fit_and_test(read):
    prior = runpy.run_path(str(ROOT / "I-0051" / "predict_duration.py"))
    measurement = runpy.run_path(str(ROOT / "I-0048" / "check_trace.py"))
    emit = prior["emit"]
    chosen = None

    def process(data, cell):
        nonlocal chosen
        (prior_index, prior_step), target_index = prior["prior_capacity"](data)
        input_curve = curve(prior_step)
        emit(cell=cell, prior_step=prior_index, power_step=target_index,
             reference_support_Ah=float(input_curve[0][-1]))
        if cell == "RW17":
            if hashlib.sha256(data).hexdigest() != prior["PINNED"][cell]:
                raise ValueError("RW17 calibration member hash changed")
            step = loadmat(io.BytesIO(data), simplify_cells=True, variable_names=["data"])["data"]["step"][target_index - 1]
            charge, voltage, _ = curve(step)
            chosen, error, count = fit_resistance(*input_curve, charge, voltage)
            return dict(stage="fitted_RW17", resistance_ohm=chosen, calibration_sse_V2=error,
                        viable_grid_count=count, baseline_s=prior["BASELINE_S"])
        if chosen is None:
            raise ValueError("Missing frozen RW17 coefficient")
        forecasts = [duration(*input_curve, chosen, step) for step in (.002, .001)]
        coarse, fine = forecasts
        if coarse["event"] != fine["event"]:
            raise ValueError("Integration grids disagree on cutoff type")
        if fine["time_s"] is not None and abs(coarse["time_s"] - fine["time_s"]) > 1:
            raise ValueError("Predicted duration did not converge")
        emit(stage="forecast_before_RW20_power_analysis", forecasts=forecasts, baseline_s=prior["BASELINE_S"])
        actual = measurement["summarize"](data)
        if actual["step"] != target_index:
            raise ValueError("Unexpected RW20 measurement step")
        baseline_error = abs(actual["duration_s"] - prior["BASELINE_S"])
        fitted_error = abs(actual["duration_s"] - fine["time_s"]) if fine["time_s"] is not None else None
        gain = baseline_error - fitted_error if fitted_error is not None else None
        return dict(stage="assessment_RW20", baseline_error_s=baseline_error,
                    fitted_error_s=fitted_error, gain_s=gain,
                    forecast_prediction_pass=bool(actual["prediction_pass"] and gain is not None and gain >= 10),
                    **actual)

    read("RW17", process)
    read("RW20", process)


def main():
    fixture()
    shared = runpy.run_path(str(ROOT / "I-0052" / "shared_archive.py"))["main"]

    def resolve(path):
        components = runpy.run_path(path)
        if Path(path).name == "predict_duration.py":
            # The shared runner binds its verified reader to this callback
            # before invoking it. Keep the predeclared two-specimen order.
            components["main"] = forecast_with_reader
        return components

    def forecast_with_reader():
        fit_and_test(forecast_with_reader.__globals__["read"])

    shared.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    shared()


if __name__ == "__main__":
    main()
