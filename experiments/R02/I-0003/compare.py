"""Check the frozen R02 comparisons from captured data. No model execution."""

import json
from itertools import product
from math import isfinite
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = list(product((1, 24, 168, 720), (0, 0.05, 0.15)))
FIELDS = "ratio cost passive gain k_s net low high".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(rows, method):
    require(isinstance(rows, list) and len(rows) == len(CASES), f"{method}: row count")
    for row, key in zip(rows, CASES):
        where = f"{method} {key}"
        require(set(row) == set(FIELDS) | {"verdict"}, f"{where}: fields")
        for field in FIELDS:
            val = row[field]
            require(type(val) in (int, float) and isfinite(val), f"{where}: invalid {field}")
        require((row["ratio"], row["cost"]) == key, f"{where}: input mismatch")
        require(row["gain"] >= 1 and row["k_s"] > 0, f"{where}: domain")
        require(row["low"] <= row["high"], f"{where}: bounds")
        require(abs(row["net"] - 0.80) <= 1e-9, f"{where}: target residual")
        verdict = ("excluded" if row["high"] < 0.80 - 1e-9 else
                   "robust" if row["low"] >= 0.80 + 1e-9 else "unresolved")
        require(row["verdict"] == verdict, f"{where}: classification")


def compare(analytic, numeric, controls):
    validate(analytic, "analytic")
    validate(numeric, "numeric")
    differences = []
    for a, b in zip(analytic, numeric):
        key = (a["ratio"], a["cost"])
        require(a["verdict"] == b["verdict"], f"{key}: verdict mismatch")
        errors = {k: abs(a[k] - b[k]) for k in ("passive", "net", "low", "high")}
        for field in ("gain", "k_s"):
            errors[field] = abs(a[field] - b[field]) / a[field]
        for field, err in errors.items():
            limit = {"gain": 1e-7, "k_s": 1e-5}.get(field, 1e-9)
            require(err <= limit, f"{key}: {field} error {err} exceeds {limit}")
        differences.append(errors)
    require(controls["passed"] is True, "control suite failed")
    cases = controls["cases"]
    require(isinstance(cases, list) and cases, "empty control suite")
    require(len({case["id"] for case in cases}) == len(cases), "duplicate control ID")
    for case in cases:
        require(type(case["expected"]) is bool and case["expected"] is case["actual"],
                f"control mismatch: {case['id']}")
    return {"pairs": len(differences), "controls": len(cases),
            "max_errors": {k: max(row[k] for row in differences) for k in differences[0]}}


def check(directory):
    def load(name):
        return json.loads((directory / (name + ".stdout")).read_bytes())
    return compare(load("analytic"), load("numeric"), load("controls"))


if __name__ == "__main__":
    for name in ("first", "repeat"):
        print(name, json.dumps(check(HERE / "runs" / name), sort_keys=True))
