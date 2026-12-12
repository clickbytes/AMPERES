"""Compare integration overhead in a fixed synthetic two-module library."""

import itertools
import json
import math
import sys


SPLITS = (0, .25, .5, .75, 1)
VOLUMES = (0, .05, .10, .20)
EFFICIENCIES = (1, .95, .90, .80)
LOADS = (0, .01, .02)
TARGET = .41


def stocks(fraction, active=1.0):
    return active * .80 * fraction, active * .51 * (1 - fraction)


def analytic(demand, low, high):
    if demand == 0:
        return low, high
    linear_time = min(1.0, max(0.0, (low - demand) / demand))
    after_linear = low - demand * linear_time
    final_low = after_linear * math.exp(-(1 - linear_time))
    return final_low, low + high - demand - final_low


def rk4(demand, low, high, steps):
    step = 1 / steps

    def rate(value):
        return -min(demand, value)

    for _ in range(steps):
        a = rate(low)
        b = rate(low + step * a / 2)
        c = rate(low + step * b / 2)
        d = rate(low + step * c)
        low_change = step * (a + 2 * b + 2 * c + d) / 6
        low += low_change
        high -= step * demand + low_change
    return low, high


def margins(demand, initial, method):
    low, high = method(demand, *initial)
    return {"low_stock": low, "high_stock": high, "endpoint_power": low + 4 * high - demand}


def feasible(demand, initial, method):
    # Exact zero is admissible. Allow IEEE-754 roundoff for a module with
    # identically zero draw or stock within this normalized unit range.
    return min(margins(demand, initial, method).values()) >= -1e-12


def bracket(initial, method):
    lo, hi = 0, sum(initial)
    if feasible(hi, initial, method):
        raise ValueError("Upper bisection endpoint unexpectedly feasible")
    while hi - lo > 1e-8:
        mid = (lo + hi) / 2
        if feasible(mid, initial, method):
            lo = mid
        else:
            hi = mid
    return lo, hi


def transform(volume, efficiency, auxiliary):
    if (not all(math.isfinite(x) for x in (volume, efficiency, auxiliary))
            or not 0 <= volume < 1 or not 0 < efficiency <= 1 or auxiliary < 0):
        raise ValueError("Invalid integration assumptions")
    active = 1 - volume
    internal = TARGET / efficiency + auxiliary
    return active, internal, internal / active


def main():
    print(json.dumps({"python": sys.version.split()[0], "target": TARGET,
                      "grid": [SPLITS, VOLUMES, EFFICIENCIES, LOADS]}), flush=True)
    numerical = [lambda q, l, h: rk4(q, l, h, 1000), lambda q, l, h: rk4(q, l, h, 2000)]
    thresholds = {}
    for fraction in SPLITS:
        initial = stocks(fraction)
        bounds = bracket(initial, analytic)
        checks = [bracket(initial, method) for method in numerical]
        if max(abs(x - y) for verified in checks for x, y in zip(bounds, verified)) > 1e-5:
            raise ValueError("Numerical threshold does not match analytic bracket")
        thresholds[fraction] = bounds
        failure = margins(bounds[1], initial, analytic)
        print(json.dumps(dict(split=fraction, threshold=bounds, rk4=checks,
                              violating_conditions=[k for k, v in failure.items() if v < -1e-12])),
              flush=True)
    ideal_pure = max(thresholds[f][1] for f in (0, 1))
    decisions = {}
    for volume, eta, auxiliary in itertools.product(VOLUMES, EFFICIENCIES, LOADS):
        active, internal, scaled = transform(volume, eta, auxiliary)
        cases = []
        for fraction in SPLITS:
            lo, hi = thresholds[fraction]
            translated = [eta * (active * b - auxiliary) for b in (lo, hi)]
            decision = "pass" if scaled <= lo else "fail" if scaled >= hi else "unresolved"
            cases.append(dict(split=fraction, decision=decision, max_external_power=translated,
                              beats_ideal_pure=translated[0] > ideal_pure))
            if min(abs(scaled - lo), abs(scaled - hi)) > 1e-5:
                for method in numerical:
                    if feasible(scaled, stocks(fraction), method) != (decision == "pass"):
                        raise ValueError("Numerical duty decision differs from analytical bracket")
            if (volume, eta, auxiliary) in ((.05, .95, .01), (.20, .80, .02)):
                direct = rk4(internal, *stocks(fraction, active), 2000)
                normalized = analytic(scaled, *stocks(fraction))
                if max(abs(a - active * b) for a, b in zip(direct, normalized)) > 1e-5:
                    raise ValueError("Direct scaled stock differs from normalized transformation")
        decisions[(volume, eta, auxiliary)] = [c["decision"] for c in cases]
        print(json.dumps(dict(overheads=[volume, eta, auxiliary], ideal_pure_upper=ideal_pure,
                              ideal_equivalent_demand=scaled, cases=cases)), flush=True)
    assert decisions[(0, 1, 0)] == ["fail", "pass", "pass", "pass", "fail"]
    rejected = 0
    for invalid in ((1, 1, 0), (0, 0, 0), (0, 1, -.01)):
        try:
            transform(*invalid)
        except ValueError:
            rejected += 1
    assert rejected == 3
    predictions = {
        "mild_survives": "pass" in decisions[(.05, .95, .01)][1:-1],
        "severe_fails": decisions[(.20, .80, .02)][1:-1] == ["fail"] * 3,
        "pure_fails": all(d[0] == d[-1] == "fail" for d in decisions.values()),
    }
    print(json.dumps(dict(invalid_controls_rejected=rejected, predictions=predictions)), flush=True)
    return 0 if all(predictions.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
