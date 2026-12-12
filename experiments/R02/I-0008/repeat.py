"""I-0008 independent forward comparator. No inversion or fitting."""

import json
import math
import sys


D = 3600.0                 # s
P0 = 2.16                  # W
W0 = 2 * P0 * D            # J
K = 1 / D                  # s^-1
ROUTES = {"passive": (1, 0), "A": (2, 1/8), "B": (4, 1/4), "N": (2, 1/4)}


def crossing(stock, gain, power):
    """Bracket the first zero of the strictly decreasing power margin."""
    def margin(t):
        return gain * K * (stock - power * t) - power

    if margin(0) <= 0:
        # No positive duration. This sentinel is not a measured crossing.
        return 0.0, 0.0, 0, 0

    lo, hi = 0.0, D
    for expansions in range(32):
        if margin(hi) <= 0:
            break
        lo, hi = hi, 2 * hi
    else:
        raise ArithmeticError("No crossing bracket")

    for steps in range(64):
        if hi - lo <= 1e-8:
            if not (margin(lo) > 0 >= margin(hi)):
                raise ArithmeticError("Lost bracket")
            return lo, hi, expansions, steps
        mid = (lo + hi) / 2
        if margin(mid) > 0:
            lo = mid
        else:
            hi = mid
    raise ArithmeticError("Bisection iteration limit")


def evaluate(route, hold, power):
    gain, fraction = ROUTES[route]
    loss = -W0 * math.expm1(-K * hold)
    cost = W0 * fraction
    available = W0 - loss - cost
    lo, hi, expansions, steps = crossing(available, gain, power)
    # Report the feasible endpoint to avoid counting work past the event.
    delivered = power * lo
    residual = available - delivered
    error = math.fsum([loss, cost, delivered, residual, -W0])
    censored = hi == 0
    if censored != (power == 8 * P0) or (not censored and lo <= 0):
        raise ArithmeticError("Unexpected start classification")
    if not (residual >= 0 and abs(error) <= 1e-6 and 0 <= hi - lo <= 1e-7):
        raise ArithmeticError("Closure or width failed")
    return dict(route=route, h_s=hold, P_W=power, duration_s=lo,
                delivered_J=delivered, residual_J=residual, hold_loss_J=loss,
                cost_J=cost, closure_error_J=error, censored=censored,
                lo_s=lo, hi_s=hi, width_s=hi-lo, doublings=expansions,
                bisections=steps)


def main():
    cases, failures = [], []
    for route in ROUTES:
        for hold, power in [(0, P0), (0, P0/2), (D/4, P0), (D/4, P0/2), (0, 8*P0)]:
            try:
                cases.append(evaluate(route, hold, power))
            except ArithmeticError as exc:
                failures.append(dict(route=route, h_s=hold, P_W=power, error=str(exc)))
    keys = {(r["route"], r["h_s"], r["P_W"]) for r in cases}
    passed = len(keys) == 20 and sum(r["censored"] for r in cases) == 4 and not failures
    print(json.dumps(dict(cases=cases, failures=failures, passed=passed),
                     allow_nan=False, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
