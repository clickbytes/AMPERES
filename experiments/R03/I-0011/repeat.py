"""I-0010 independent SOC quadrature for the eight fixed synthetic cases."""

import json
import math
import sys


CAPACITY_C = 3.0 * 3600
OUTPUT_W = 2.16
# U(z) intercept and slope in V, resistance in ohms, cutoff in V, eta, auxiliary W.
CASES = {
    "ideal": (3.6, 0, 0, 2, 1, 0),
    "resistive": (3.6, 0, 0.1, 2, 1, 0),
    "voltage": (2.8, 1.4, 0.1, 3, 1, 0),
    "fold": (2.6, 1.6, 1, 1.2, 1, 0),
    "onset": (3.6, 0, 0.1, 3.55, 1, 0),
    "infeasible": (2.5, 0, 1, 1, 1, 0),
    "device": (3.6, 0, 0.1, 2, 0.9, 0.12),
    "invalid": (3.6, 0, 0.1, 2, 0, 0.12),
}
FIELDS = ("duration_s", "cell_J", "out_J", "source_J", "heat_J",
          "aux_J", "conversion_J", "charge_C")


def first_event(base, slope, rp, vmin):
    start = base + slope
    disc = start**2 - 4 * rp
    if disc < 0:
        return "infeasible", 1.0
    if disc == 0:
        return "fold", 1.0
    if (start + math.sqrt(disc)) / 2 <= vmin:
        return "voltage cutoff", 1.0

    # On the upper branch V decreases to sqrt(RP) as U decreases.
    # Only a larger cutoff voltage is reached before the fold.
    if vmin > math.sqrt(rp):
        event, stop_u = "voltage cutoff", vmin + rp / vmin
    else:
        event, stop_u = "fold", 2 * math.sqrt(rp)
    if slope == 0 or stop_u < base:
        return "empty", 0.0
    return event, (stop_u - base) / slope


def integrate(n, end, base, slope, resistance, power, aux, conversion):
    # z = end + (1-end)x² smooths the square-root fold. At x=0 the
    # Jacobian vanishes and current is finite, so that node contributes zero.
    def node(j):
        x = j / n
        z = end + (1 - end) * x**2
        u = base + slope * z
        v = (u + math.sqrt(u**2 - 4 * resistance * power)) / 2
        current = power / v
        dt_dx = CAPACITY_C * 2 * (1 - end) * x / current
        weight = 1 if j == n else (4 if j % 2 else 2)
        rates = (1, v * current, OUTPUT_W, u * current, current**2 * resistance,
                 aux, conversion, current)
        return tuple(rate * dt_dx * weight for rate in rates)

    columns = zip(*(node(j) for j in range(1, n + 1)))
    result = dict(zip(FIELDS, (math.fsum(c) / (3 * n) for c in columns)))
    result["intervals"] = n
    result["charge_error_C"] = result["charge_C"] - CAPACITY_C * (1 - end)
    result["source_error_J"] = result["source_J"] - result["heat_J"] - result["cell_J"]
    result["device_error_J"] = (result["cell_J"] - result["out_J"]
                                - result["aux_J"] - result["conversion_J"])
    return result


def solve(base, slope, resistance, vmin, eta, aux):
    if not (0 < eta <= 1 and aux >= 0 and resistance >= 0 and base > 0
            and slope >= 0 and OUTPUT_W > 0):
        return dict(event="invalid", z_end=None, coarse=None, **dict.fromkeys(FIELDS))
    power = OUTPUT_W / eta + aux
    event, end = first_event(base, slope, resistance * power, vmin)
    if end == 1:
        return dict(event=event, z_end=end, coarse=None, **dict.fromkeys(FIELDS, 0.0))
    if not 0 <= end < 1:
        raise ArithmeticError("Event outside SOC domain")

    args = (end, base, slope, resistance, power, aux, OUTPUT_W * (1 / eta - 1))
    coarse = integrate(128, *args)
    fine = integrate(256, *args)
    for row in (coarse, fine):
        if (abs(row["charge_error_C"]) > 0.01 or abs(row["source_error_J"]) > 0.5
                or abs(row["device_error_J"]) > 0.5):
            raise ArithmeticError("Unbalanced charge or energy")
    if slope == 0:
        exact = CAPACITY_C * (base + math.sqrt(base**2 - 4 * resistance * power)) / (2 * power)
        fine["constant_duration_s"] = exact
        if abs(fine["duration_s"] - exact) > 0.1:
            raise ArithmeticError("Constant-case discrepancy")
    return dict(event=event, z_end=end, coarse=coarse, **fine)


if __name__ == "__main__":
    report = {}
    failed = False
    for name, params in CASES.items():
        try:
            report[name] = solve(*params)
        except (ArithmeticError, ValueError) as error:
            failed = True
            report[name] = {"error": str(error)}
            print(name, error, file=sys.stderr)
    print(json.dumps(report, allow_nan=False, sort_keys=True))
    sys.exit(int(failed))
