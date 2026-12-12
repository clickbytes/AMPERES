"""Independent R02 controls. All fixture judgments are in control-design.md."""

import json
import math
from fractions import Fraction


def inventory(side):
    # Each tuple records X cores, Y cores and signed elementary charges.
    species = {"X": (1, 0, 0), "X+": (1, 0, 1),
               "Y": (0, 1, 0), "Y+": (0, 1, 1)}
    return tuple(map(sum, zip(*(species[name] for name in side))))


def main():
    cases = []

    def record(case_id, expected, actual, **details):
        cases.append(dict(id=case_id, expected=expected, actual=actual, details=details))

    joule = (1, 2, -2)
    watt = (1, 2, -3)
    second = (0, 0, 1)
    for label, expected, factors in (("D1", True, (watt, second)), ("D2", False, (watt,))):
        dims = tuple(map(sum, zip(*factors)))
        record(label, expected, dims == joule, kg_m_s=dims, required=joule)

    left = ("X", "Y+")
    before = inventory(left)
    for suffix, right, cores_ok, charge_ok in (
        ("1", ("X+", "Y"), True, True),
        ("2", ("X+", "X"), False, True),
        ("3", ("X", "Y"), True, False),
    ):
        after = inventory(right)
        record("M" + suffix, cores_ok, before[:2] == after[:2], reactants=left,
               products=right, xy_in=before[:2], xy_out=after[:2])
        record("C" + suffix, charge_ok, before[2] == after[2], reactants=left,
               products=right, charge_in_e=before[2], charge_out_e=after[2])

    delta_g, other = -10, 2
    for label, expected, terminal in (("G1", True, 7), ("G2", True, 8), ("G3", False, 9)):
        counted = terminal + other
        record(label, expected, counted <= -delta_g, terminal_J=terminal,
               other_J=other, counted_J=counted, delta_G_J=delta_g)

    charge, controls = 8, 2
    for label, expected, out in (("S1", True, 9), ("S2", True, 10), ("S3", False, 11)):
        dissipation = charge + controls - out
        record(label, expected, dissipation >= 0, charging_J=charge,
               controls_J=controls, output_J=out, dissipation_J=dissipation)

    gap = math.log(2)
    required = math.exp(-gap)
    for label, expected, forward, reverse in (("K1", True, 1, 2), ("K2", False, 2, 1)):
        ratio = forward / reverse
        record(label, expected, abs(ratio - required) <= 1e-12, delta_G0_over_RT=gap,
               forward=forward, reverse=reverse, ratio=ratio, required=required)

    hourly, hours, seconds = 1, 1, 3600
    for label, expected, rate in (("U1", True, Fraction(1, 3600)), ("U2", False, Fraction(1))):
        exposure = rate * seconds
        record(label, expected, hourly * hours == exposure, per_hour=hourly, hours=hours,
               per_second=str(rate), seconds=seconds, exposure_in_seconds_basis=str(exposure),
               exposure_in_hours_basis=hourly * hours)

    passed = len({row["id"] for row in cases}) == len(cases) == 18 and all(
        row["actual"] is row["expected"] for row in cases
    )
    print(json.dumps(dict(passed=passed, cases=cases), allow_nan=False, sort_keys=True))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
