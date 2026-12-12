"""I-0023 independent computation by clipping each affine candidate to its active set."""

from fractions import Fraction as F
import json


P = F("2.16")
L = F(".02")
EXACT = ((0, P, 0), (20, P, 0))
POWER = (0, 3)
FIXTURES = {
    "sparse": (POWER, L, EXACT, (20, 20)),
    "noisy": (POWER, L, ((0, P, F(".01")), (20, P, F(".01"))), (20, 20)),
    "bracket": (POWER, L, EXACT, (20, 22)),
    "rectangle": ((F("2.1384"), F("2.1816")), None, (), (17990, 18010)),
    "inconsistent": (POWER, L, ((0, P, 0), (10, 3, 0)), (10, 10)),
    "unknown": (None, None, ((20, P, 0),), (20, 22)),
}
PREDICTIONS = {
    "sparse": (F("41.2"), F("45.2")),
    "noisy": (F(41), F("45.4")),
    "bracket": (F("41.2"), F("49.56")),
}


def conflict(bounds, rate, samples):
    # A lower cone can exceed an upper cone somewhere iff their apex
    # separation violates the triangle inequality bound. Constant limits
    # need only be checked at the apex of each cone.
    floor, ceiling = bounds
    for t, p, e in samples:
        if p - e > ceiling or p + e < floor:
            return f"sample at {t} s conflicts with continuous limits"
        for u, v, f in samples:
            if p - e > v + f + rate * abs(t - u):
                return f"lower constraint at {t} s exceeds upper propagated from {u} s"
    return None


def clip(line, candidates, start, stop):
    """Keep only x where line(x) >= every rival. Ties at a point have no area."""
    m, c = line
    for slope, intercept in candidates:
        delta = m - slope
        gap = intercept - c
        if delta > 0:
            start = max(start, gap / delta)
        elif delta < 0:
            stop = min(stop, gap / delta)
        elif gap > 0:
            return None
        if start >= stop:
            return None
    return start, stop


def integrate(limit, rate, samples, stop, sign):
    # Transform the upper problem into a maximum of negated powers.
    # On a slab between sample times each transformed cone is affine.
    knots = sorted({F(0), F(stop)} | {F(t) for t, _, _ in samples if 0 < t < stop})
    cuts = [F(0)]
    area = F(0)
    for a, b in zip(knots, knots[1:]):
        lines = {(F(0), sign * F(limit))}
        for t, p, e in samples:
            slope = rate if b <= t else -rate
            lines.add((slope, sign * p - e - slope * t))
        spans = []
        for line in sorted(lines):
            part = clip(line, lines, a, b)
            if part:
                spans.append((*part, *line))
        for left, right, m, c in sorted(spans):
            if left != cuts[-1]:
                raise ArithmeticError("active intervals overlap or have a gap")
            area += sign * (right - left) * (c + m * (left + right) / 2)
            cuts.append(right)
        if cuts[-1] != b:
            raise ArithmeticError("incomplete active interval coverage")
    return area, list(map(str, cuts))


def solve(bounds, rate, samples, window):
    unavailable = dict(lo_J=None, hi_J=None, width_J=None, lo_cuts_s=None, hi_cuts_s=None)
    if bounds is None or window is None or (rate is None and samples):
        return dict(status="abstain", reason="unsupported between-sample guarantee or clock",
                    **unavailable)
    reason = conflict(bounds, rate, samples)
    if reason:
        return dict(status="inconsistent", reason=reason, **unavailable)
    lo, lower_cuts = integrate(bounds[0], rate, samples, window[0], 1)
    hi, upper_cuts = integrate(bounds[1], rate, samples, window[1], -1)
    if hi < lo or lo < 0:
        raise ArithmeticError("invalid work ordering")
    return dict(status="bounded", lo_J=str(lo), hi_J=str(hi), width_J=str(hi - lo),
                lo_cuts_s=lower_cuts, hi_cuts_s=upper_cuts)


def check(name, row):
    if name in ("inconsistent", "unknown"):
        expected = "inconsistent" if name == "inconsistent" else "abstain"
        return row["status"] == expected and row["lo_J"] is row["hi_J"] is row["width_J"] is None
    if row["status"] != "bounded":
        return False
    lo, hi = F(row["lo_J"]), F(row["hi_J"])
    if name == "rectangle":
        return lo < 38880 < hi
    if name == "sparse":
        (a, pa, _), (b, pb, _) = EXACT
        central = (b - a) * (pa + pb) / 2
        row.update(central_trapezoid_J=str(central), certifies_target=lo >= F("43.2"))
        if not (central == F("43.2") and lo < central < hi):
            return False
    return (lo, hi) == PREDICTIONS[name]


def main():
    cases, failures = {}, []
    for name, args in FIXTURES.items():
        try:
            cases[name] = solve(*args)
            if not check(name, cases[name]):
                failures.append([name, "prediction mismatch"])
        except (ArithmeticError, ValueError, TypeError) as error:
            failures.append([name, str(error)])
            cases[name] = dict(status="abstain", reason=str(error), lo_J=None, hi_J=None,
                               width_J=None, lo_cuts_s=None, hi_cuts_s=None)
    passed = not failures and len(cases) == 6
    print(json.dumps(dict(passed=passed, cases=cases, failures=failures), indent=2, sort_keys=True))
    return int(not passed)


if __name__ == "__main__":
    raise SystemExit(main())
