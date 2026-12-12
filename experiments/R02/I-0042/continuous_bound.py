"""Bound endpoint power over all fractions of the fixed synthetic library."""

import json
import math
import sys


GRID = 10000
STOCK_SLOPE = .80
TOTAL_SLOPE = 4 * (.80 - .51)
DERIVATIVE_LOW = TOTAL_SLOPE - 3 * STOCK_SLOPE
DERIVATIVE_HIGH = TOTAL_SLOPE - 3 * STOCK_SLOPE * math.exp(-1)
LIPSCHITZ = max(abs(DERIVATIVE_LOW), abs(DERIVATIVE_HIGH))


def analytical_margin(fraction, demand):
    low_initial = STOCK_SLOPE * fraction
    ratio = low_initial / demand
    if ratio <= 1:
        low_end = low_initial * math.exp(-1)
    elif ratio < 2:
        low_end = demand * math.exp(ratio - 2)
    else:
        low_end = low_initial - demand
    return 4 * (.51 + .29 * fraction - demand) - 3 * low_end - demand


def grid_margin(fraction, demand):
    low_start = fraction * .80
    high_start = (1 - fraction) * .51
    switch_time = min(1.0, max(0.0, low_start / demand - 1))
    low_final = (low_start - demand * switch_time) * math.exp(-(1 - switch_time))
    high_final = high_start - (demand - (low_start - low_final))
    return low_final + 4 * high_final - demand


def verify(demand):
    candidates = [(0, "pure_high_ceiling"), (1, "pure_low_ceiling")]
    for boundary in (1, 2):
        fraction = boundary * demand / STOCK_SLOPE
        if 0 < fraction < 1:
            candidates.append((fraction, f"regime_boundary_{boundary}"))
    ratio = 2 + math.log(TOTAL_SLOPE / (3 * STOCK_SLOPE))
    fraction = ratio * demand / STOCK_SLOPE
    if 1 < ratio < 2 and 0 < fraction < 1:
        candidates.append((fraction, "stationary_exponential"))
    for sample_ratio in (1, ratio, 2):
        derivative = TOTAL_SLOPE - 3 * STOCK_SLOPE * math.exp(sample_ratio - 2)
        if abs(derivative) > LIPSCHITZ + 1e-14:
            raise ValueError("Invalid derivative bound")
    values = [(analytical_margin(f, demand), f, reason) for f, reason in candidates]
    maximum, fraction, reason = max(values)
    grid_max, grid_fraction = max((grid_margin(i / GRID, demand), i / GRID) for i in range(GRID + 1))
    grid_upper = grid_max + LIPSCHITZ / (2 * GRID)
    if not grid_max - 1e-10 <= maximum <= grid_upper + 1e-10:
        raise ValueError("Analytic stationary bound disagrees with full grid bound")
    return dict(demand=demand, maximum=maximum, fraction=fraction, regime=reason,
                grid_lo=grid_max, grid_hi=grid_upper, grid_fraction=grid_fraction,
                lipschitz=LIPSCHITZ, candidates=values)


def main():
    print(json.dumps({"python": sys.version.split()[0], "grid_intervals": GRID}), flush=True)
    ideal = verify(.41)
    failed_tuple = verify((.41 / .95 + .01) / .95)
    print(json.dumps({"ideal": ideal, "mild_overhead": failed_tuple}, sort_keys=True), flush=True)
    assert ideal["maximum"] > 0 and ideal["grid_lo"] > 0
    assert failed_tuple["maximum"] < 0 and failed_tuple["grid_hi"] < 0


if __name__ == "__main__":
    main()
