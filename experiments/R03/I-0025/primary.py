"""Exact closed-interval calculation for the I-0025 synthetic baseline."""

from fractions import Fraction as F
from itertools import product, pairwise
import json


CURRENTS = (F("0.60"), F("0.90"), F("1.20"))
CASES = (
    ("shared-005", ".04", ".005", True),
    ("shared-010", ".04", ".010", True),
    ("shared-015", ".04", ".015", True),
    ("independent-005", ".04", ".005", False),
    ("narrow-005", ".005", ".005", True),
)


def centers(i):
    a, b = F("3.51") - i / 10, F("3.57") - i / 5
    if min(a, b) <= 3:
        raise ValueError("Voltage limit violated")
    return a, b


def overlap(i, beta, sigma):
    a, b = centers(i)
    lo, hi = max(a, b) - beta - sigma, min(a, b) + beta + sigma
    return (lo, hi) if lo <= hi else None


def project(i, j, beta, sigma, shared):
    """Project collisions at both readings onto x, the first voltage."""
    first = overlap(i, beta, sigma)
    if first is None or overlap(j, beta, sigma) is None:
        return None
    if not shared:
        return first

    lo, hi = first
    a, b = centers(i)
    c, d = centers(j)
    # Given x, each bias is in [-beta,beta] intersect [x-center ± sigma].
    # Store affine bounds as (slope, intercept). For a shared second
    # reading, bias_A - bias_B must intersect [d-c-2*sigma,d-c+2*sigma].
    # Equivalently both oriented minimum differences must obey their cap.
    for u, v, cap in ((a, b, d-c+2*sigma), (b, a, c-d+2*sigma)):
        lower = [(0, -beta), (1, -u-sigma)]
        upper = [(0, beta), (1, -v+sigma)]
        for (m, r), (n, s) in product(lower, upper):
            # (m-n)*x <= cap-r+s, with m-n in {-1,0,1}.
            rhs = cap - r + s
            if m > n:
                hi = min(hi, rhs)
            elif m < n:
                lo = max(lo, -rhs)
            elif rhs < 0:
                return None
    return (lo, hi) if lo <= hi else None


def sweep(i, first, pairs):
    """A closed collision interval makes its endpoints ambiguous too."""
    if first is None:
        return [], ()
    cuts = set(first)
    for j in CURRENTS:
        if pairs[i, j] is not None:
            cuts.update(pairs[i, j])
    ordered = sorted(cuts)
    cells = []
    decisions = []
    for l, h in sorted([(x, x) for x in ordered] + list(pairwise(ordered))):
        x = (l + h) / 2
        choice = next((j for j in CURRENTS if pairs[i, j] is None
                       or not pairs[i, j][0] <= x <= pairs[i, j][1]), None)
        cells.append(dict(lo=l, hi=h, point=l == h, second=choice))
        decisions.append(choice)
    if None in decisions:
        return cells, None
    return cells, (max(decisions),)


def best(paths):
    # Empty path denotes pre-observation abstention. Tuple ordering then
    # implements the current tie break among paths with equal score.
    options = [(F(0), ())]
    for path in paths:
        options.append((sum(path) / 10 - 1, path))
    negative, path = min(options)
    return -negative, path


def scenario(case, beta, sigma, shared):
    beta, sigma = F(beta), F(sigma)
    first = {i: overlap(i, beta, sigma) for i in CURRENTS}
    pairs = {(i, j): project(i, j, beta, sigma, shared)
             for i, j in product(CURRENTS, repeat=2)}
    cells, adaptive = {}, []
    for i in CURRENTS:
        cells[str(i)], tail = sweep(i, first[i], pairs)
        if tail is not None:
            adaptive.append((i,) + tail)
    paths = {
        "one": [(i,) for i in CURRENTS if first[i] is None],
        "fixed": [p for p, collision in pairs.items() if collision is None],
        "adaptive": adaptive,
    }
    out = dict(case=case, one={str(i): first[i] is None for i in CURRENTS},
               pairs={f"{i},{j}": bounds for (i, j), bounds in pairs.items()},
               first_overlap={str(i): first[i] for i in CURRENTS},
               adaptive_cells=cells)
    for kind, choices in paths.items():
        score, path = best(choices)
        out[kind + "_score"] = score
        out[kind + "_cost"] = sum(path) / 10 if path else None
        out[kind + "_policy"] = (",".join(map(str, path)) if kind == "fixed"
                                  else str(path[0])) if path else None
    _, chosen = best(p for options in paths.values() for p in options)
    out["selected_policy"] = ",".join(map(str, chosen)) or None
    out["adaptive_gain"] = out["adaptive_score"] - max(out["one_score"], out["fixed_score"])
    _, action = best(adaptive)
    # Equal-width closed supports have a singleton-model region exactly
    # when their centers differ. No measurement occurs after abstention.
    out["adaptive_early_possible"] = bool(action and len(set(centers(action[0]))) == 2)
    return out


def main():
    rows = [scenario(*args) for args in CASES]
    low, medium, high, independent, narrow = rows
    checks = {
        "shared-005": not any(low["one"].values())
                      and low["fixed_cost"] == low["adaptive_cost"] == F(".15"),
        "shared-010": medium["fixed_cost"] == medium["adaptive_cost"] == F(".18"),
        "shared-015": high["selected_policy"] is None,
        "independent-005": independent["selected_policy"] is None,
        "narrow-005": narrow["one_policy"] == "9/10" and narrow["one_cost"] == F(".09")
                      and narrow["selected_policy"] == "9/10",
    }
    print(json.dumps(dict(scenarios=rows, checks=checks, passed=all(checks.values())),
                     default=str, sort_keys=True))


if __name__ == "__main__":
    main()
