"""Frozen nominal arithmetic, never a substitution for measured delivery."""

from decimal import Decimal as D, getcontext
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
getcontext().prec = 48


def decimal_si(ref):
    pi = D("3.1415926535897932384626433832795028841971693993751")
    radius_m = ref["max_diameter_mm"] / 2000
    volume_m3 = pi * radius_m**2 * ref["max_height_mm"] / 1000
    charge_C = ref["capacity_Ah"] * 3600
    energy_J = ref["nominal_voltage_V"] * charge_C
    # Active mass needed for one coulomb on each side, kg per coulomb.
    kg_per_C = 1 / D(3862 * 3600) + 1 / D(200 * 3600)
    return {
        "cm3": volume_m3 * 10**6,
        "Wh": energy_J / 3600,
        "Wh_L": energy_J / volume_m3 / 3600000,
        "pair_Wh_kg": D("3.5") / kg_per_C * D("0.7") / 3600,
        **{f"index_{i}_Wh": energy_J * i / 360000 for i in ref["targets_index"]},
    }


def direct(ref):
    volume = math.pi * ref["max_diameter_mm"] ** 2 * ref["max_height_mm"] / 4000
    nominal = ref["nominal_voltage_V"] * ref["capacity_Ah"]
    return {
        "cm3": volume,
        "Wh": nominal,
        "Wh_L": nominal * 1000 / volume,
        "pair_Wh_kg": 3862 * 200 / (3862 + 200) * 3.5 * 0.7,
        **{f"index_{i}_Wh": nominal * (i / 100) for i in ref["targets_index"]},
    }


def main():
    raw = (ROOT / "data/reference.json").read_bytes()
    ref = json.loads(raw, parse_float=D, parse_int=D)
    a, b = decimal_si(ref), direct(json.loads(raw))
    # Printed values from the pinned benchmark, with precision retained.
    printed = {
        "cm3": "17.7159", "Wh": "10.8", "Wh_L": "609.6", "pair_Wh_kg": "466",
        "index_100_Wh": "10.8", "index_125_Wh": "13.5", "index_150_Wh": "16.2",
        "index_200_Wh": "21.6", "index_300_Wh": "32.4", "index_500_Wh": "54",
    }
    if a.keys() != b.keys() or a.keys() != printed.keys():
        raise ValueError("Inconsistent nominal target list")
    results = {}
    for key, value in a.items():
        relative = abs(D.from_float(b[key]) - value) / abs(value)
        target = D(printed[key])
        tolerance = D("0.5").scaleb(target.as_tuple().exponent)
        results[key] = dict(decimal_si=str(value), direct=b[key], relative_error=str(relative),
                            printed=str(target), half_unit=str(tolerance),
                            paths_agree=relative <= D("1e-12"),
                            printed_agrees=abs(target - value) <= tolerance)
    checks = {
        "unmeasured": ref["matched_delivered_Wh"] is None,
        "energy_field": a["Wh"] == ref["nominal_energy_Wh"],
        "geometry_field": abs(a["cm3"] - ref["bounding_volume_cm3"]) <= D("1e-12") * a["cm3"],
    }
    passed = all(checks.values()) and all(
        r["paths_agree"] and r["printed_agrees"] for r in results.values()
    )
    print(json.dumps(dict(passed=passed, checks=checks, results=results,
                          input_sha256=sha256(raw).hexdigest()), indent=2, allow_nan=False))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
