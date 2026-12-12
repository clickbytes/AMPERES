"""Bracket the maximum feasible normalized duty in the synthetic family."""

import json
import runpy
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def trajectory(q, low, high, steps):
    """Track both greedy stocks and the minimum margin at RK4 endpoints."""
    dt = 1 / steps
    smallest = min(low, high, low + 4 * high - q)

    def rate(stock):
        return -min(q, stock)

    for _ in range(steps):
        a = rate(low)
        b = rate(low + dt * a / 2)
        c = rate(low + dt * b / 2)
        d = rate(low + dt * c)
        withdrawn = -dt * (a + 2 * b + 2 * c + d) / 6
        low -= withdrawn
        high -= q * dt - withdrawn
        smallest = min(smallest, low, high, low + 4 * high - q)
    return dict(steps=steps, minimum_margin=smallest, terminal_low=low, terminal_high=high)


def main():
    bounded = runpy.run_path(str(ROOT / "I-0042" / "continuous_bound.py"))
    sharing = runpy.run_path(str(ROOT / "I-0041" / "overheads.py"))
    analytic, stocks = sharing["analytic"], sharing["stocks"]
    lo, hi = .41, .47
    lower, upper = bounded["verify"](lo), bounded["verify"](hi)
    if not lower["maximum"] >= 0 > upper["maximum"]:
        raise ValueError("Initial demand bracket does not straddle zero")
    while hi - lo > 1e-8:
        q = (lo + hi) / 2
        record = bounded["verify"](q)
        if record["maximum"] >= 0:
            lo, lower = q, record
        else:
            hi, upper = q, record
    fraction = lower["fraction"]
    initial = stocks(fraction)
    end = analytic(lo, *initial)
    if min(*end, lower["maximum"]) < 0:
        raise ValueError("Endpoint optimizer lacks a feasible analytic witness")
    histories = [trajectory(lo, *initial, n) for n in (1000, 2000)]
    if any(h["minimum_margin"] < -1e-6 for h in histories):
        raise ValueError("Numerical trajectory fails at the analytic witness")
    checks = 0
    for q in (lo - 2e-5, hi + 2e-5):
        for f in [n / 100 for n in range(101)] + [fraction]:
            margins = sharing["margins"](q, stocks(f), analytic)
            # Identically zero stock in the pure endpoints is not a
            # near-threshold ambiguity for their active module or power.
            if f == 0:
                del margins["low_stock"]
            if f == 1:
                del margins["high_stock"]
            margin = min(margins.values())
            if abs(margin) <= 1e-5:
                continue
            value = trajectory(q, *stocks(f), 2000)["minimum_margin"]
            if (value >= -1e-6) != (margin >= 0):
                raise ValueError("Sampled numeric duty differs from analytic feasibility")
            checks += 1
    sampled_best = .44258129831403503
    mild_demand = (.41 / .95 + .01) / .95
    result = dict(python=sys.version.split()[0], duty_bracket=[lo, hi], witness_fraction=fraction,
                  witness_endpoint_margin=lower["maximum"], excluded_upper_margin=upper["maximum"],
                  terminal_stocks=end, trajectory_checks=histories, grid_decisions_checked=checks,
                  mild_external_bracket=[.95 * (.95 * q - .01) for q in (lo, hi)],
                  max_volume_only=[1 - .41 / q for q in (lo, hi)],
                  min_efficiency_only=[.41 / q for q in (hi, lo)],
                  max_auxiliary_only=[q - .41 for q in (lo, hi)],
                  prediction_pass=sampled_best < lo <= hi < mild_demand)
    print(json.dumps(result, sort_keys=True), flush=True)
    return 0 if result["prediction_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
