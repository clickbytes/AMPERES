"""Synthetic robust duty under rectangular and coupled tolerances."""

import json
import math
import sys


TARGET = .41
FRACTIONS = (0, .25, .5, .75, 1)
ADVERSE = (.79, .50, .98, 3.92)
FAVORABLE = (.81, .52, 1.02, 4.08)


def exact(q, low, high, b0, b1):
    switch = min(1.0, max(0.0, (low - q / b0) / q)) if q > 0 else 0
    left = (low - q * switch) * math.exp(-b0 * (1 - switch)) if q > 0 else low
    right = low + high - q - left
    return min(left, right, b0 * left + b1 * right - q)


def numerical(q, low, high, b0, b1, count):
    dt = 1 / count

    def rate(value):
        return -min(q, b0 * value)

    minimum = min(low, high, b0 * low + b1 * high - q)
    for _ in range(count):
        a = rate(low)
        b = rate(low + dt * a / 2)
        c = rate(low + dt * b / 2)
        d = rate(low + dt * c)
        delta = dt * (a + 2 * b + 2 * c + d) / 6
        low += delta
        high -= dt * q + delta
        minimum = min(minimum, low, high, b0 * low + b1 * high - q)
    return minimum


def initial(f, coefficients):
    low, high, b0, b1 = coefficients
    if not 0 < b0 < b1:
        raise ValueError("Uncertain ceilings reverse their order")
    return f * low, (1 - f) * high, b0, b1


def bracket(values, evaluate):
    left, right = 0.0, values[0] + values[1]
    while right - left > 1e-8:
        q = (left + right) / 2
        if evaluate(q, *values) >= -1e-12:
            left = q
        else:
            right = q
    return left, right


def external(q, volume, eta, aux):
    return eta * ((1 - volume) * q - aux)


def joint_extreme(q, aux, worst):
    def at(v):
        return external(q, v, .96 + 2 * v, aux)

    stationary = (1.04 * q - 2 * aux) / (4 * q)
    sites = [0.0, .02] + ([stationary] if 0 < stationary < .02 else [])
    choose = min if worst else max
    answer = choose((at(v), v) for v in sites)
    grid = choose(at(i * .02 / 10000) for i in range(10001))
    if abs(answer[0] - grid) > 1e-6:
        raise ValueError("Coupled external capability disagrees with grid")
    return answer


def joint_demand_check(aux):
    # d'(v) has numerator P(4v - 1.04) + s(0.96 + 2v)^2.
    # Its derivative is positive over the declared interval.
    def numerator(v):
        return TARGET * (4 * v - 1.04) + aux * (.96 + 2 * v) ** 2

    def at(v):
        return (TARGET / (.96 + 2 * v) + aux) / (1 - v)

    sites = [0.0, .02]
    if numerator(0) < 0 < numerator(.02):
        left, right = 0, .02
        for _ in range(40):
            mid = (left + right) / 2
            if numerator(mid) < 0:
                left = mid
            else:
                right = mid
        sites.append((left + right) / 2)
    value, worst = max((at(v), v) for v in sites)
    if abs(value - max(at(i * .02 / 10000) for i in range(10001))) > 1e-8:
        raise ValueError("Coupled demand check failed")
    return dict(max_equivalent_demand=value, volume_at_max=worst)


def classify(worst, best):
    if worst[0] >= TARGET:
        return "robust"
    if best[1] < TARGET:
        return "infeasible"
    if worst[1] < TARGET <= best[0]:
        return "conditionally_feasible"
    return "unresolved"


def main():
    print(json.dumps(dict(python=sys.version.split()[0], target=TARGET, adverse=ADVERSE,
                          favorable=FAVORABLE, joint_demand=joint_demand_check(.002))))
    classifications = []
    for f in FRACTIONS:
        worst_initial, best_initial = initial(f, ADVERSE), initial(f, FAVORABLE)
        low = bracket(worst_initial, exact)
        high = bracket(best_initial, exact)
        for values, expected in ((worst_initial, low), (best_initial, high)):
            for n in (1000, 2000):
                fn = lambda *args: numerical(*args, n)
                found = bracket(values, fn)
                if max(abs(x - y) for x, y in zip(expected, found)) > 1e-5:
                    raise ValueError("Numerical threshold exceeds comparison tolerance")
        small = tuple(external(q, .02, .99, .002) for q in low)
        large = tuple(external(q, .05, .95, .01) for q in low)
        coupled = tuple(joint_extreme(q, .002, True)[0] for q in low)
        joint_best = tuple(joint_extreme(q, 0, False)[0] for q in high)
        box = tuple(external(q, .02, .96, .002) for q in low)
        decision = dict(small=classify(small, high), larger=classify(large, high),
                        joint=classify(coupled, joint_best), box=classify(box, high))
        classifications.append((decision, coupled[0] > box[1]))
        print(json.dumps(dict(fraction=f, worst_ideal=low, best_ideal=high, small=small, larger=large,
                              joint=coupled, independent_box=box, decisions=decision,
                              joint_low_volume=joint_extreme(low[0], .002, True)[1])))
    checks = dict(mixed_robust=any(c[0]["small"] == "robust" for c in classifications[1:-1]),
                  no_large_robust=all(c[0]["larger"] != "robust" for c in classifications),
                  box_stricter=any(c[1] for c in classifications[1:-1]))
    print(json.dumps(dict(predictions=checks)), flush=True)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
