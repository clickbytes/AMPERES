"""I-0023 primary. Exact synthetic pre-stop work bounds, in SI units."""

import json
from fractions import Fraction as F
from itertools import combinations, pairwise


def bound(limits, rate, samples, a, b, *, known_origin=True):
    a, b = F(a), F(b)
    cuts = {F(0), a, b}

    def report(status, reason=None, lo=None, hi=None):
        return dict(status=status, reason=reason, lo_J=lo, hi_J=hi,
                    width_J=None if lo is None else hi - lo, cuts_s=sorted(cuts))

    if not known_origin:
        return report("abstain", "Unknown time origin")
    if limits is None:
        return report("abstain", "No continuous guarantee")
    floor, ceiling = map(F, limits)
    if rate is None and samples:
        return report("abstain", "No sample interpolation guarantee")
    points = [tuple(map(F, sample)) for sample in samples]
    cuts.update(t for t, _, _ in points)
    pieces = []
    for left, right in pairwise(sorted(cuts)):
        lower = [(F(0), floor)]
        upper = [(F(0), ceiling)]
        for t, p, e in points:
            # On this entire interval |x-t| has a fixed affine branch.
            m = F(rate) if t <= left else -F(rate)
            lower.append((-m, p - e + m*t))
            upper.append((m, p + e - m*t))
        local = {left, right}
        for (m, c), (n, d) in combinations(lower + upper, 2):
            if m != n:
                root = (d - c) / (m - n)
                if left < root < right:
                    local.add(root)
        cuts.update(local)
        for x in sorted(local):
            pieces.append((x, max(m*x + c for m, c in lower),
                           min(m*x + c for m, c in upper)))
    # Between cuts both envelopes are affine. Endpoints suffice for feasibility.
    for t, low, high in pieces:
        if low > high:
            return report("inconsistent", f"Lower exceeds upper at {t} s")
    lo = hi = F(0)
    for (x, l0, h0), (y, l1, h1) in pairwise(pieces):
        if y <= a:
            lo += (y - x) * (l0 + l1) / 2
        hi += (y - x) * (h0 + h1) / 2
    return report("bounded", lo=lo, hi=hi)


def main():
    exact = [(0, "2.16", 0), (20, "2.16", 0)]
    noisy = [(t, p, ".01") for t, p, _ in exact]
    cases = {
        "sparse": bound((0, 3), ".02", exact, 20, 20),
        "noisy": bound((0, 3), ".02", noisy, 20, 20),
        "bracket": bound((0, 3), ".02", exact, 20, 22),
        "rectangle": bound(("2.1384", "2.1816"), None, [], 17990, 18010),
        "inconsistent": bound((0, 3), ".02", [exact[0], (10, 3, 0)], 10, 10),
        "unknown": bound(None, None, [exact[1]], 20, 22),
    }
    sparse = cases["sparse"]
    central = sum((y - x)*(F(p) + F(q))/2
                  for (x, p, _), (y, q, _) in pairwise(exact))
    sparse["central_trapezoid_J"] = central
    expected = {"sparse": ("41.2", "45.2"), "noisy": ("41", "45.4"),
                "bracket": ("41.2", "49.56")}
    checks = {name: cases[name]["status"] == "bounded" and
              (cases[name]["lo_J"], cases[name]["hi_J"]) == (F(lo), F(hi))
              for name, (lo, hi) in expected.items()}
    rectangle = cases["rectangle"]
    checks["rectangle"] = (rectangle["status"] == "bounded" and
                           rectangle["lo_J"] < 38880 < rectangle["hi_J"])
    checks["inconsistent"] = cases["inconsistent"]["status"] == "inconsistent"
    checks["unknown"] = cases["unknown"]["status"] == "abstain"
    checks["central_cannot_certify"] = (checks["sparse"] and central == F("43.2")
                                        and sparse["lo_J"] < central < sparse["hi_J"])
    print(json.dumps(dict(passed=all(checks.values()), cases=cases, checks=checks),
                     default=str, sort_keys=True))


if __name__ == "__main__":
    main()
