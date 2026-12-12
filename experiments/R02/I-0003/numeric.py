"""Direct value search for R02 I-0003. No analytic maximizing rate is used."""

import json
import sys
from dataclasses import dataclass
from decimal import Decimal as D, localcontext


WINDOW = D(3600)
TARGET = D("0.80")
GUARD = D("1e-9")
PAD = D("1e-42")
RATE_REL = D("1e-15")
GAIN_REL = D("1e-12")
MAX_EXPAND = 64
MAX_RATE = 192
MAX_GAIN = 96


class Unresolved(Exception):
    """Stop instead of classifying a case without a verified bracket."""


@dataclass(frozen=True)
class Peak:
    rate: D
    value: D
    left: D
    right: D
    lower: D
    upper: D
    expansions: int
    iterations: int


def require(condition, reason):
    if not condition:
        raise Unresolved(reason)


def envelope(left, right, hold, gain, cost):
    # The two factors have opposite monotonicity on the rate interval.
    retained = (-left * hold).exp()
    released = 1 - (-gain * right * WINDOW).exp()
    return retained * released - cost


def maximize(hold, gain, cost):
    def f(rate):
        return envelope(rate, rate, hold, gain, cost)

    left, right = D(0), 1 / hold
    for expansions in range(MAX_EXPAND + 1):
        if f(right / 2) > f(right) + PAD:
            break
        right *= 2
    else:
        raise Unresolved("could not bracket the rate peak")

    # Golden-section contraction. Reuse an interior evaluation after each cut.
    weight = (D(5).sqrt() - 1) / 2
    a = right - weight * (right - left)
    b = left + weight * (right - left)
    fa, fb = f(a), f(b)
    for iterations in range(MAX_RATE + 1):
        width = right - left
        if width <= RATE_REL * left:
            break
        if fa < fb:
            left, a, fa = a, b, fb
            b = left + weight * (right - left)
            fb = f(b)
        else:
            right, b, fb = b, a, fa
            a = right - weight * (right - left)
            fa = f(a)
    else:
        raise Unresolved("rate search exhausted its iteration cap")

    # Verify a wider bracket using fresh comparisons, including after any tie.
    rate = (left + right) / 2
    lo, hi = left - 2 * width, right + 2 * width
    require(0 < lo < rate < hi, "degenerate rate bracket")
    value = f(rate)
    require(value > max(f(lo), f(hi)) + PAD, "rate bracket not verified")
    lower = value - PAD
    upper = envelope(lo, hi, hold, gain, cost) + PAD
    require(0 <= upper - lower <= D("1e-12"), "peak envelope too wide")
    return Peak(rate, value, lo, hi, lower, upper, expansions, iterations)


def gain_search(hold, cost, passive, diag):
    # Every fixed positive rate improves monotonically with gain.
    require(passive.upper < TARGET, "target not separated from tied maximum")
    left, below = D(1), passive
    right = D(2)
    for expansion in range(MAX_EXPAND + 1):
        above = maximize(hold, right, cost)
        if above.lower >= TARGET:
            break
        if above.upper < TARGET:
            left, below = right, above
        right *= 2
    else:
        raise Unresolved("no verified feasible gain")

    for iteration in range(MAX_GAIN + 1):
        diag.update(gain_expansions=expansion, gain_iterations=iteration,
                    gain_bracket=[left, right],
                    net_at_left_upper=below.upper, net_at_right_lower=above.lower)
        if right - left <= GAIN_REL * left:
            require(below.upper < TARGET <= above.lower, "gain bracket lost")
            return right, above
        # A candidate whose envelope straddles the target gives no cut.
        # Probe either side instead of inferring feasibility from rounding.
        for fraction in (D("0.5"), D("0.25"), D("0.75")):
            trial = left + fraction * (right - left)
            peak = maximize(hold, trial, cost)
            if peak.upper < TARGET:
                left, below = trial, peak
                break
            if peak.lower >= TARGET:
                right, above = trial, peak
                break
        else:
            raise Unresolved("gain probes unresolved")
    raise Unresolved("gain search exhausted its iteration cap")


def classify(low, high):
    if high < TARGET - GUARD:
        return "excluded"
    if low >= TARGET + GUARD:
        return "robust"
    return "unresolved"


def solve(ratio, cost, diag):
    hold = ratio * WINDOW
    passive = maximize(hold, D(1), cost)
    diag["tied_peak"] = vars(passive)
    gain, peak = gain_search(hold, cost, passive, diag)
    diag.update(selected_peak=vars(peak), residual=peak.value - TARGET)
    require(gain >= 1 and peak.rate > 0, "gain or rate outside domain")
    require(abs(peak.value - TARGET) <= D("1e-9"), "target residual too large")

    # Cost is additive. At fixed gain the only interior rate extremum is
    # the maximum. Verify that its entire bracket lies in the installed range.
    left, right = D("0.9") * peak.rate, D("1.1") * peak.rate
    require(left < peak.left < peak.right < right, "peak not inside installed range")
    high_cost = cost + D("0.01")
    ends = [envelope(k, k, hold, gain, high_cost) for k in (left, right)]
    low, high = min(ends), peak.value
    diag.update(installed_interval=[left, right], high_cost_endpoint_values=ends,
                high_bound=[peak.lower, peak.upper])
    require(low <= max(ends) <= high, "inconsistent rectangle bounds")
    verdict = classify(low, high)
    require(classify(low - PAD, peak.lower) == verdict == classify(low + PAD, peak.upper),
            "classification sensitive to numerical enclosure")

    table = dict(ratio=ratio, cost=float(cost), passive=float(passive.value),
                 gain=float(gain), k_s=float(peak.rate), net=float(peak.value),
                 low=float(low), high=float(high), verdict=verdict)
    json.dumps(table, allow_nan=False)
    return table


def main():
    rows = []
    failed = False
    with localcontext() as ctx:
        ctx.prec = 48
        for ratio in (1, 24, 168, 720):
            for cost in (D(0), D("0.05"), D("0.15")):
                diag = {"ratio": ratio, "cost": cost, "decimal_precision": ctx.prec}
                try:
                    row = solve(ratio, cost, diag)
                except (ArithmeticError, ValueError, Unresolved) as error:
                    failed = True
                    diag["failure"] = str(error)
                    row = dict(ratio=ratio, cost=float(cost), passive=None, gain=None,
                               k_s=None, net=None, low=None, high=None, verdict="unknown")
                print(json.dumps(diag, sort_keys=True, default=str, allow_nan=False),
                      file=sys.stderr)
                rows.append(row)
    print(json.dumps(rows, sort_keys=True, allow_nan=False))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
