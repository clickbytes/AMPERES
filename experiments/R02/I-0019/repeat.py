"""I-0019 independent normalized-time RK4 and endpoint audit."""

import json
import sys
from decimal import Decimal as D, getcontext
from fractions import Fraction as F


getcontext().prec = 42
LOW, HIGH = D("0.80"), D("0.51")
B_LOW, B_HIGH = 1, 4
GRID = ("0", "0.25", "0.5", "0.75", "1")


def integrate(f, q, steps):
    """Continue the prescribed low draw even if the implied high draw fails."""
    dt = D(1) / steps
    low = f * LOW
    initial = low + (1 - f) * HIGH
    high = initial - low
    max_error = D(0)
    first_bad = None

    def flow(w):
        return min(q, B_LOW * w)

    for i in range(steps + 1):
        t = i * dt
        high = initial - t * q - low
        margin = B_LOW * low + B_HIGH * high - q
        max_error = max(max_error, abs(low + high + t * q - initial))
        if first_bad is None and (low < 0 or high < 0 or margin < 0):
            first_bad = t
        if i == steps:
            break
        # All intermediate slopes use the same throttling law. No transition
        # time is supplied to the integrator.
        a = flow(low)
        b = flow(low - dt * a / 2)
        c = flow(low - dt * b / 2)
        d = flow(low - dt * c)
        low -= dt * (a + 2*b + 2*c + d) / 6

    full = min(low, high, margin) >= 0
    return dict(steps=steps, low_end=float(low), high_end=float(high),
                margin=float(margin), full=full, hypothetical=not full,
                first_bad_grid_time=None if first_bad is None else float(first_bad),
                conservation=float(max_error))


def endpoint_bound():
    # e^(-1/2) is strictly below 1 - 1/2 + (1/2)^2/2 by the alternating
    # remainder. That rational upper bound equals the required stock.
    h = F(1, 2)
    q = F(1, 2)
    upper = 1 - h + h*h/2
    strict = upper - q <= q / 4
    remaining = D("-0.5").exp() - D("0.5")
    return dict(extended_margin=float(4 * remaining - D("0.5")),
                extended_stock_margin=float(remaining - D("0.125")),
                survival_strict_upper=str(upper), extended_excluded=strict)


def main():
    cases, failures = [], []
    probes = [(label, D(label), D("0.41")) for label in GRID]
    probes.extend([("equality", D(1), D("0.40")),
                   ("insufficient", D("0.5"), D("0.70"))])
    predictions = {"0": False, "1": False, "0.5": True,
                   "equality": True, "insufficient": False}
    for label, f, q in probes:
        coarse = integrate(f, q, 1024)
        fine = integrate(f, q, 4096)
        cases.append(dict(case=label, f=float(f), q=float(q), coarse=coarse, **fine))
        for field in ("low_end", "high_end", "margin"):
            if abs(coarse[field] - fine[field]) > 1e-6:
                failures.append(f"{label} refinement {field}")
        if coarse["full"] != fine["full"]:
            failures.append(f"{label} decision changes under refinement")
        for result in (coarse, fine):
            if result["conservation"] > 1e-10:
                failures.append(f"{label} conservation")
            if result["full"] != (result["first_bad_grid_time"] is None):
                failures.append(f"{label} interior violation inconsistent with endpoint")
        if label in predictions and fine["full"] != predictions[label]:
            failures.append(f"{label} prediction")
        if label == "equality" and (fine["margin"] != 0 or fine["high_end"] != 0):
            failures.append("Pure low deadline equality")
        if label == "insufficient" and not (
            q > f * LOW + (1 - f) * HIGH and fine["low_end"] + fine["high_end"] < 0
        ):
            failures.append("Stock deficit")
    bound = endpoint_bound()
    if not bound["extended_excluded"] or bound["extended_margin"] >= 0:
        failures.append("Extended library endpoint bound")
    report = dict(passed=not failures, failures=failures, cases=cases, **bound)
    print(json.dumps(report, allow_nan=False, sort_keys=True))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
