"""I-0025 independent vertex oracle and exact first-observation policy sweep."""

import json
import sys
from fractions import Fraction as F
from itertools import combinations, product


CURRENTS = (F(3, 5), F(9, 10), F(6, 5))
CASES = (
    ("shared-005", True, F(".04"), F(".005")),
    ("shared-010", True, F(".04"), F(".010")),
    ("shared-015", True, F(".04"), F(".015")),
    ("independent-005", False, F(".04"), F(".005")),
    ("narrow-005", True, F(".005"), F(".005")),
)


def volts(i):
    return F("3.51") - i / 10, F("3.57") - i / 5


def overlap(i, radius):
    v, w = volts(i)
    left, right = max(v, w) - radius, min(v, w) + radius
    return (left, right) if left <= right else None


def vertex(rows):
    """Solve three active row equations, rejecting dependent planes."""
    matrix = [list(map(F, row)) for row in rows]
    for k in range(3):
        pivot = next((r for r in range(k, 3) if matrix[r][k]), None)
        if pivot is None:
            return None
        matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
        scale = matrix[k][k]
        matrix[k] = [v / scale for v in matrix[k]]
        for r in range(3):
            if r != k:
                multiplier = matrix[r][k]
                matrix[r] = [a - multiplier*b for a, b in zip(matrix[r], matrix[k])]
    return tuple(row[-1] for row in matrix)


def shared_collision(i, j, beta, sigma):
    # Variables (first reading x, bias under A, bias under B). Each row
    # represents a*x+b*u+c*v <= d. A common second reading exists exactly
    # when the two biased second voltages differ by at most 2 sigma.
    ai, bi = volts(i)
    aj, bj = volts(j)
    planes = [
        (0, 1, 0, beta), (0, -1, 0, beta),
        (0, 0, 1, beta), (0, 0, -1, beta),
        (1, -1, 0, ai+sigma), (-1, 1, 0, sigma-ai),
        (1, 0, -1, bi+sigma), (-1, 0, 1, sigma-bi),
        (0, 1, -1, bj-aj+2*sigma), (0, -1, 1, aj-bj+2*sigma),
    ]
    xs = set()
    for active in combinations(planes, 3):
        point = vertex(active)
        if point is None:
            continue
        x, u, v = point
        if all(a*x + b*u + c*v <= d for a, b, c, d in planes):
            xs.add(x)
    # A nonempty compact polytope has extrema at vertices, including
    # lower-dimensional supports. Convexity fills the projected interval.
    return (min(xs), max(xs)) if xs else None


def sweep(i, first_overlap, collisions):
    """Resolve the ambiguous closed interval. Outside it stop on a singleton."""
    if first_overlap is None:
        return i / 10, []
    cuts = set(first_overlap)
    for j in CURRENTS:
        pair = collisions[i, j]
        if pair is not None:
            if not first_overlap[0] <= pair[0] <= pair[1] <= first_overlap[1]:
                raise ArithmeticError("Projection outside first overlap")
            cuts.update(pair)
    ordered = sorted(cuts)
    probes = ordered + [(a+b)/2 for a, b in zip(ordered, ordered[1:])]
    chosen, cells = [], []
    for x in sorted(probes):
        allowed = []
        for j in CURRENTS:
            pair = collisions[i, j]
            if pair is None or x < pair[0] or x > pair[1]:
                allowed.append(j)
        second = min(allowed, default=None)
        chosen.append(second)
        cells.append(dict(x=str(x), endpoint=x in cuts,
                          second=None if second is None else str(second)))
    if None in chosen:
        return None, cells
    return (i + max(chosen)) / 10, cells


def action(key):
    return ",".join(map(str, key))


def best(options):
    # Lexicographic tuple order places abstention first at score zero.
    cost, selected = min([(F(1), ())] + [(c, k) for k, c in options.items() if c is not None])
    return (str(cost) if selected else None, str(1 - cost),
            action(selected) if selected else None)


def scenario(label, shared, beta, sigma):
    intervals = {i: overlap(i, beta + sigma) for i in CURRENTS}
    pairs = {}
    for i, j in product(CURRENTS, repeat=2):
        if shared:
            pair = shared_collision(i, j, beta, sigma)
        else:
            pair = intervals[i] if intervals[j] is not None else None
        pairs[i, j] = pair
    one = {(i,): i/10 if intervals[i] is None else None for i in CURRENTS}
    fixed = {(i, j): (i+j)/10 if p is None else None for (i, j), p in pairs.items()}
    adaptive, policies = {}, {}
    for i in CURRENTS:
        adaptive[i,], policies[str(i)] = sweep(i, intervals[i], pairs)

    row = {
        "case": label,
        "one": {action(k): v is not None for k, v in one.items()},
        "pairs": {action(k): None if p is None else list(map(str, p)) for k, p in pairs.items()},
        "adaptive_cells": policies,
        "adaptive_by_first": {action(k): None if v is None else str(v) for k, v in adaptive.items()},
    }
    for name, options in (("one", one), ("fixed", fixed), ("adaptive", adaptive)):
        cost, score, policy = best(options)
        row[name+"_cost"], row[name+"_score"], row[name+"_policy"] = cost, score, policy
    chosen = row["adaptive_policy"]
    # Supports have the same radius. A nonempty singleton region exists
    # exactly when the two centers differ.
    row["adaptive_early_possible"] = chosen is not None and len(set(volts(F(chosen)))) == 2
    row["adaptive_improves"] = F(row["adaptive_score"]) > max(F(row["one_score"]), F(row["fixed_score"]))
    return row


def main():
    cases = [scenario(*params) for params in CASES]
    expected = {
        "shared-005": (None, "3/20", "3/20"),
        "shared-010": (None, "9/50", "9/50"),
        "shared-015": (None, None, None),
        "independent-005": (None, None, None),
    }
    failures = []
    for row in cases:
        label = row["case"]
        if label in expected:
            observed = tuple(row[k+"_cost"] for k in ("one", "fixed", "adaptive"))
            if observed != expected[label]:
                failures.append(label)
        elif row["one_cost"] != "9/100" or row["one_policy"] != "9/10":
            failures.append(label)
    print(json.dumps(dict(scenarios=cases, failures=failures, passed=not failures),
                     sort_keys=True, allow_nan=False))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
