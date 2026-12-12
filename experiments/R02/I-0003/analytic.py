"""I-0003. Analytic maximization over leakage followed by bisection in gain."""

import json
import math
import sys


WINDOW_S = 3600.0
RATIOS = (1, 24, 168, 720)
COSTS = (0.0, 0.05, 0.15)
TARGET = 0.80
GUARD = 1e-9
MAX_DOUBLINGS = 64
MAX_BISECTIONS = 80
GAIN_RTOL = 1e-13
RESIDUAL_ATOL = 1e-12


def finite(value):
    if not math.isfinite(value):
        raise ArithmeticError(f"nonfinite value {value!r}")
    return value


def optimum_rate(ratio, gain):
    """k* in inverse seconds for h/d = ratio."""
    return finite(math.log1p(gain / ratio) / (gain * WINDOW_S))


def net_work(rate, ratio, gain, cost):
    retained = math.exp(-rate * (ratio * WINDOW_S))
    released = -math.expm1(-gain * rate * WINDOW_S)
    return finite(retained * released - cost)


def minimum_gain(ratio, cost, diagnostic):
    def residual(gain):
        rate = optimum_rate(ratio, gain)
        return net_work(rate, ratio, gain, cost) - TARGET

    left = right = 1.0
    r_left = r_right = residual(left)
    # The passive bound implies a strict negative sign for the frozen inputs.
    if r_left >= 0:
        raise ArithmeticError("unexpected feasible passive row")
    for step in range(1, MAX_DOUBLINGS + 1):
        left, r_left = right, r_right
        right *= 2.0
        r_right = residual(right)
        diagnostic.update(doublings=step, bracket=[left, right],
                          residuals=[r_left, r_right])
        if r_right >= 0:
            break
    else:
        raise ArithmeticError("gain bracket missing")

    for step in range(1, MAX_BISECTIONS + 1):
        mid = left + (right - left) / 2
        if not left < mid < right:
            raise ArithmeticError("bisection stalled")
        r_mid = residual(mid)
        if r_mid >= 0:
            right, r_right = mid, r_mid
        else:
            left, r_left = mid, r_mid
        width = (right - left) / right
        diagnostic.update(bisections=step, bracket=[left, right],
                          residuals=[r_left, r_right], relative_width=width)
        if width <= GAIN_RTOL and r_left < 0 <= r_right <= RESIDUAL_ATOL:
            return right
    raise ArithmeticError("gain bisection did not converge")


def solve(ratio, cost, diagnostic):
    passive = net_work(optimum_rate(ratio, 1.0), ratio, 1.0, cost)
    gain = minimum_gain(ratio, cost, diagnostic)
    rate = optimum_rate(ratio, gain)
    net = net_work(rate, ratio, gain, cost)
    a, b = 0.9 * rate, 1.1 * rate
    if not (gain >= 1 and 0 < a < rate < b):
        raise ArithmeticError("invalid design or stationary point")

    # The cost is additive. Only the two rate endpoints can minimize f.
    low = min(net_work(k, ratio, gain, cost + 0.01) for k in (a, b))
    high = max(net_work(k, ratio, gain, cost) for k in (a, rate, b))
    diagnostic.update(net_residual=net - TARGET, rate_interval_s_inv=[a, b])
    if not (low <= net <= high and abs(net - TARGET) <= RESIDUAL_ATOL):
        raise ArithmeticError("invalid extrema or nominal residual")
    if high < TARGET - GUARD:
        verdict = "excluded"
    elif low >= TARGET + GUARD:
        verdict = "robust"
    else:
        verdict = "unresolved"
    return dict(ratio=ratio, cost=cost, passive=passive, gain=gain,
                k_s=rate, net=net, low=low, high=high, verdict=verdict)


def main():
    rows = []
    for ratio in RATIOS:
        for cost in COSTS:
            diagnostic = dict(ratio=ratio, cost=cost, converged=False)
            try:
                rows.append(solve(ratio, cost, diagnostic))
                diagnostic["converged"] = True
            finally:
                print(json.dumps(diagnostic, allow_nan=False), file=sys.stderr)
    if len(rows) != 12:
        raise RuntimeError("incomplete case grid")
    print(json.dumps(rows, allow_nan=False, indent=2))


if __name__ == "__main__":
    main()
