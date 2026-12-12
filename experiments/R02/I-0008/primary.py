"""I-0008 synthetic first-capability cutoff and two-load inversion."""

import json
from math import exp, isfinite


D = 3600
P0 = 2.16
W0 = 2 * P0 * D
K = 1 / D
HOLDS = (0, D // 4)
LOADS = (P0, P0 / 2)
OVERLOAD = 8 * P0
ROUTES = {"passive": (1, 0), "A": (2, 1 / 8), "B": (4, 1 / 4), "N": (2, 1 / 4)}
TIME_TOL = 1e-6
WORK_TOL = 1e-6
PARAM_TOL = 1e-8


def forward(route, h, power):
    g, c = ROUTES[route]
    held = W0 * exp(-K * h)
    cost = c * W0
    available = held - cost
    threshold = power / (g * K)
    # A failed start cannot leave more work than was available after debit.
    residual = min(available, threshold)
    duration = max(0.0, (available - threshold) / power)
    delivered = power * duration
    loss = W0 - held
    closure = W0 - (loss + cost + delivered + residual)
    return dict(route=route, h_s=h, P_W=power, g=g, c=c,
                hold_loss_J=loss, cost_J=cost, available_J=available,
                initial_ceiling_W=g * K * available, duration_s=duration,
                delivered_J=delivered, residual_J=residual, closure_J=closure,
                censored=duration == 0)


def recover(h, first, second):
    """Only measured (power, duration) pairs and known initial/hold data enter."""
    (p, t), (q, u) = first, second
    if p == q:
        return dict(status="abstain", reason="repeated_power")
    if min(t, u) <= 0:
        return dict(status="abstain", reason="censored")
    held = W0 * exp(-K * h)
    y_p, y_q = held - p * t, held - q * u
    slope = (y_p - y_q) / (p - q)
    intercept = y_p - slope * p
    if slope <= 0:
        return dict(status="abstain", reason="nonpositive_slope")
    return dict(status="identified", slope_s=slope, intercept_J=intercept,
                g=1 / (K * slope), c=intercept / W0)


def admissibility(times, h, center, radius):
    """Intersect the compatible finite candidate sets across the two loads."""
    pair = ("A", "B")
    joint = set(pair)
    observations = []
    for power in LOADS:
        predictions = {r: times[r, h, power] for r in pair}
        mid = (sum(predictions.values()) / 2 if center == "midpoint"
               else predictions[center])
        lo, hi = mid - radius, mid + radius
        compatible = [r for r, t in predictions.items()
                      if lo - TIME_TOL <= t <= hi + TIME_TOL]
        joint.intersection_update(compatible)
        # Also show the overlap of the two predicted observation bands.
        left = max(predictions.values()) - radius
        right = min(predictions.values()) + radius
        if 0 < left - right <= TIME_TOL:
            left = right = (left + right) / 2
        overlap = [left, right] if left <= right else None
        observations.append(dict(P_W=power, evidence_s=[lo, hi],
                                 overlap_s=overlap, candidates=compatible,
                                 count=len(compatible)))
    return dict(h_s=h, center=center, radius_s=radius, loads=observations,
                candidates=sorted(joint), count=len(joint),
                status="identified" if len(joint) == 1 else "abstain")


def main():
    cases, contrasts, recovery, evidence, abstentions, failures = [], [], [], [], [], []
    times = {}
    grid = [(r, h, p) for h in HOLDS for p in LOADS for r in ROUTES]
    grid.extend((r, 0, OVERLOAD) for r in ROUTES)
    for route, h, power in grid:
        row = forward(route, h, power)
        cases.append(row)
        times[route, h, power] = row["duration_s"]
        finite = all(isfinite(v) for v in row.values() if isinstance(v, (int, float)))
        valid = (finite and abs(row["closure_J"]) <= WORK_TOL
                 and min(row["hold_loss_J"], row["cost_J"], row["delivered_J"],
                         row["residual_J"]) >= 0)
        if power == OVERLOAD:
            valid &= (row["initial_ceiling_W"] < power and row["censored"]
                      and row["delivered_J"] == 0 and row["residual_J"] == row["available_J"])
        else:
            valid &= (row["initial_ceiling_W"] > power and row["duration_s"] > 0
                      and abs(row["residual_J"] - power / (K * row["g"])) <= WORK_TOL)
        if not valid:
            failures.append(["ledger_or_cutoff", route, h, power])

    missing = [key for key in grid if key not in times]
    if len(times) != 20 or len(cases) != 20 or sum(r["censored"] for r in cases) != 4:
        failures.append(["coverage"])

    for h in HOLDS:
        for power, a, b, expected in (
            (P0, "A", "B", 0), (P0 / 2, "A", "B", 900),
            (P0, "A", "passive", 900), (P0, "B", "passive", 900),
            (P0, "N", "passive", 0), (P0 / 2, "N", "passive", -1800),
        ):
            actual = times[a, h, power] - times[b, h, power]
            contrasts.append(dict(h_s=h, P_W=power, first=a, second=b,
                                  expected_s=expected, actual_s=actual))
            if abs(actual - expected) > TIME_TOL:
                failures.append(["contrast", h, power, a, b])

        for route, (g, c) in ROUTES.items():
            first, second = [(p, times[route, h, p]) for p in LOADS]
            result = recover(h, first, second)
            recovery.append(dict(route=route, h_s=h, **result))
            if (result["status"] != "identified" or abs(result["g"] - g) > PARAM_TOL
                    or abs(result["c"] - c) > PARAM_TOL):
                failures.append(["recovery", route, h])
            controls = [("repeated_power", first)]
            if h == 0:
                controls.append(("censored", (OVERLOAD, times[route, h, OVERLOAD])))
            for expected, other in controls:
                check = recover(h, first, other)
                abstentions.append(dict(route=route, h_s=h, expected=expected, **check))
                if check != dict(status="abstain", reason=expected):
                    failures.append(["abstention", route, h, expected])

        for center, radius in (("A", 0), ("B", 0), ("midpoint", 500)):
            test = admissibility(times, h, center, radius)
            evidence.append(test)
            target = [center] if radius == 0 else ["A", "B"]
            status = "identified" if radius == 0 else "abstain"
            if (test["candidates"] != target or test["status"] != status
                    or test["loads"][0]["count"] != 2
                    or test["loads"][1]["count"] != len(target)):
                failures.append(["admissibility", h, center])

    passed = not failures and not missing
    report = dict(passed=passed, cases=cases, contrasts=contrasts, recovery=recovery,
                  admissibility=evidence, abstentions=abstentions,
                  missing=missing, failures=failures)
    print(json.dumps(report, allow_nan=False, sort_keys=True, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
