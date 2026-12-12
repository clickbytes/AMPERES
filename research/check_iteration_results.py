"""Reconcile selected I-0030 through I-0056 results against their local captures."""

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "experiments"


def captured(stage, iteration, failed=False):
    directory = ROOT / stage / iteration / "runs"
    expected = 1 if failed else 0
    actual = json.loads((directory / "exit.json").read_text())["exit"]
    if actual != expected:
        raise ValueError(f"{iteration}: exit {actual}, expected {expected}")
    errors = (directory / "primary.stderr").read_text()
    if not failed and errors:
        raise ValueError(f"{iteration}: unexpected stderr")
    rows = [json.loads(line) for line in (directory / "primary.stdout").read_text().splitlines()]
    return rows, errors


def require(condition, label):
    if not condition:
        raise ValueError(label)


def main():
    rows, _ = captured("R03", "I-0030")
    require(len(rows) == 8 and rows[-1]["count"] == 1056 and rows[-1]["rpt_csv_count"] == 865,
            "I-0030 catalogue count")
    rows, _ = captured("R03", "I-0031")
    pairs = [r for r in rows if "cell" in r]
    require(len(pairs) == 17 and all(r["unambiguous_pair"] and len(r["files"]["gitt_discharge"]) == 2 for r in pairs),
            "I-0031 disjoint cell pairs and two GITT paths")

    rows, _ = captured("R03", "I-0032")
    require([(r["rows"], r["duplicates"], r["decreasing"]) for r in rows if "rows" in r]
            == [(35246, 0, 0), (6916, 0, 0)], "I-0032 checked trace counts")
    rows, _ = captured("R03", "I-0033")
    require(rows[-1]["test_points"] == 376 and rows[-1]["mae_reduction_V"] >= .010,
            "I-0033 within-cell improvement")
    rows, _ = captured("R03", "I-0034")
    frozen, refit = rows[-2:]
    require(frozen["stage"] == "frozen_transfer" and refit["stage"] == "secondary_refit"
            and frozen["reduction_V"] >= .010, "I-0034 frozen transfer and later refit")
    rows, _ = captured("R03", "I-0035")
    resting = next(r for r in rows if "median_shift_V" in r)
    require(resting["eligible"] == 25 and resting["median_shift_V"] >= .005, "I-0035 resting recovery")
    rows, error = captured("R03", "I-0036", failed=True)
    require("hash differs" in error and all("model_comparison" not in row for row in rows),
            "I-0036 expected intake failure")
    for iteration, points in (("I-0037", 767), ("I-0038", 1475)):
        rows, _ = captured("R03", iteration)
        require(rows[-1]["test_points"] == points and rows[-1]["gain_V"] >= .005, f"{iteration} rest comparison")

    rows, _ = captured("R02", "I-0039")
    require(rows[-1]["controls_passed"] and rows[-1]["invalid_controls_rejected"] == 5,
            "I-0039 synthetic branch controls")
    rows, _ = captured("R03", "I-0040")
    require(rows[-1]["stage"] == "held_out_F" and rows[-1]["points"] == 168
            and 0 <= rows[-1]["gain_V"] < .005 and not rows[-1]["prediction_pass"],
            "I-0040 below-threshold result")
    rows, _ = captured("R02", "I-0041", failed=True)
    cases = [r for r in rows if "cases" in r]
    survivors = sum(any(c["decision"] == "pass" for c in r["cases"]) for r in cases)
    require(len(cases) == 48 and survivors == 7 and rows[-1]["predictions"] == {
        "mild_survives": False, "severe_fails": True, "pure_fails": True
    }, "I-0041 failed positive prediction")
    rows, _ = captured("R02", "I-0042")
    require(rows[-1]["mild_overhead"]["grid_hi"] < 0 < rows[-1]["ideal"]["grid_lo"],
            "I-0042 sign of continuous bounds")
    rows, _ = captured("R02", "I-0043")
    lo, hi = rows[-1]["duty_bracket"]
    require(0 < hi - lo <= 1e-8 and min(rows[-1]["terminal_stocks"]) > 0
            and rows[-1]["witness_endpoint_margin"] > 0 > rows[-1]["excluded_upper_margin"],
            "I-0043 duty bracket and witness")

    for iteration, expected in (("I-0044", "HTTP Error 403"), ("I-0045", "URLError"), ("I-0048", "URLError")):
        _, error = captured("R03", iteration, failed=True)
        require(expected in error, f"{iteration} expected transfer failure")
    rows, _ = captured("R03", "I-0046")
    require(rows[-1]["entries"] == 14 and rows[-1]["subject_labels"] == ["RW17", "RW18", "RW19", "RW20"],
            "I-0046 NASA catalogue")
    rows, _ = captured("R03", "I-0047")
    require(rows[-1]["decoded_bytes"] == 20568 and 105 in rows[-1]["keyword_lines"],
            "I-0047 NASA instructions")
    rows, _ = captured("R03", "I-0049")
    measured = rows[-1]
    require(sum(r.get("body_bytes", 0) for r in rows) == 16_571_218 and rows[-2]["rows"] == 770
            and abs(measured["power_W"][1] - 15) <= .75 and math.isclose(
                measured["trap_Wh"], measured["integral_trap_J"] / 3600, abs_tol=1e-12),
            "I-0049 NASA trace arithmetic")
    rows, _ = captured("R03", "I-0050")
    second = rows[-1]
    require(rows[-2]["rows"] == 722 and abs(second["power_W"][1] - 15) <= .75
            and math.isclose(second["trap_Wh"], second["integral_trap_J"] / 3600, abs_tol=1e-12)
            and second["temperature_rows"] == 722 and max(second["temperature_C"]) < -273.15,
            "I-0050 second electrical trace with invalid temperature channel")
    rows, error = captured("R03", "I-0051", failed=True)
    require("URLError" in error and all("stage" not in row for row in rows), "I-0051 failed transport")
    rows, _ = captured("R03", "I-0052")
    prospective, result = [r for r in rows if r.get("cell") == "RW19" and r["stage"] != "prior_capacity"]
    require(prospective["stage"] == "prediction_before_power_analysis"
            and result["stage"] == "assessment" and result["gain_s"] < 0
            and not result["forecast_prediction_pass"], "I-0052 failed time forecast")
    rows, _ = captured("R03", "I-0053")
    require(rows[-1]["forecast_prediction_pass"] and rows[-1]["gain_s"] >= 10,
            "I-0053 voltage-map holdout")
    rows, _ = captured("R03", "I-0054")
    require(rows[-1]["stage"] == "aggregate" and rows[-1]["mean_absolute_errors_s"][2] < 35,
            "I-0054 common-set comparison")
    rows, _ = captured("R03", "I-0055")
    require(rows[-1]["completed"] == 3 and min(rows[-1]["gains_s"]) >= 5 and rows[-1]["prediction_pass"],
            "I-0055 later-cycle forecast")
    rows, _ = captured("R03", "I-0056")
    require(rows[-1]["completed"] == 3 and max(rows[-1]["gains_s"]) < 0 and not rows[-1]["prediction_pass"],
            "I-0056 sequential recalibration failed")
    print("Selected I-0030 through I-0056 captures agree with the reported outcomes, including the archived failures.")


if __name__ == "__main__":
    main()
