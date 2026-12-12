"""I-0026: exhaustive survivor subsets and bottom-up finite-budget tests."""

import json
import sys
from fractions import Fraction as F
from itertools import combinations


H = ("H00", "H01", "H10", "H11")
ACTIONS = "XYZ"


def subsets(items, minimum=0):
    for k in range(minimum, len(items) + 1):
        yield from combinations(items, k)


POSTERIORS = tuple(subsets(H, 1))
PLANS = tuple("".join(keys) for keys in subsets(ACTIONS))


def possible(survivors, intervals):
    """Some reading belongs to precisely these hypotheses.

    Intersect all included intervals. Subtract the union of excluded closed
    intervals by sweeping just their covers, without sampling any midpoints.
    """
    lo = max(intervals[h][0] for h in survivors)
    hi = min(intervals[h][1] for h in survivors)
    if hi < lo:
        return False
    omitted = sorted(intervals[h] for h in H if h not in survivors)
    covered = lo
    for a, b in omitted:
        if b < lo:
            continue
        if a > covered:
            return True
        covered = max(covered, b)
        if covered >= hi:
            return False
    return True


def fixed_guarantee(plan, bands):
    # Independent errors give Cartesian supports. A pair is distinguishable
    # iff at least one selected coordinate has a strict positive gap.
    for i, j in combinations(H, 2):
        for key in plan:
            x, y = bands[key][i], bands[key][j]
            if x[1] < y[0] or y[1] < x[0]:
                break
        else:
            return False
    return True


def solve(error, last_z):
    means = {"H00": (0, 0, 0), "H01": (0, 1, 0),
             "H10": (1, 0, 0), "H11": (1, 0, last_z)}
    bands = {key: {h: (v[col]-error, v[col]+error) for h, v in means.items()}
             for col, key in enumerate(ACTIONS)}
    fixed = {plan: fixed_guarantee(plan, bands) for plan in PLANS if plan}
    partitions = {key: [s for s in POSTERIORS if possible(s, bands[key])]
                  for key in ACTIONS}

    # With independent errors, past observations only eliminate candidates.
    # Construct every conditional support once, removing impossible outcomes.
    outcomes = {}
    for state in POSTERIORS:
        for key in ACTIONS:
            next_states = {tuple(h for h in state if h in s) for s in partitions[key]}
            next_states.discard(())
            if {h for s in next_states for h in s} != set(state):
                raise ArithmeticError("Incomplete outcome coverage")
            outcomes[state, key] = next_states

    # A Boolean table for each available-action set and budget. A first
    # action wins only if every possible observation has a winning suffix.
    winning = {(s, plan): len(s) == 1 for s in POSTERIORS for plan in PLANS}
    feasible = [winning[H, ACTIONS]]
    roots = [[]]
    for _budget in range(1, 4):
        previous, winning = winning, {}
        for state in POSTERIORS:
            for plan in PLANS:
                options = [key for key in plan
                           if all(previous[child, plan.replace(key, "")]
                                  for child in outcomes[state, key])]
                winning[state, plan] = len(state) == 1 or bool(options)
                if state == H and plan == ACTIONS:
                    roots.append(options)
        feasible.append(winning[H, ACTIONS])
    depth = next((n for n, ok in enumerate(feasible) if ok), None)

    def labels(states):
        return sorted(",".join(s) for s in states)

    return dict(
        partitions={key: labels(parts) for key, parts in partitions.items()},
        fixed=fixed, adaptive_depth=depth,
        adaptive_root=None if depth is None else min(roots[depth]),
        adaptive_feasible=feasible, roots_by_budget=roots,
        conditional={",".join(s): {key: labels(outcomes[s, key]) for key in ACTIONS}
                     for s in POSTERIORS},
    )


def main():
    cases = {"nominal": solve(F("0.1"), F(1)),
             "touching": solve(F("0.5"), F(1)),
             "held_out": solve(F("0.1"), F("0.15"))}
    failures = []
    for name, result in cases.items():
        nominal = name == "nominal"
        if any(ok != (nominal and plan == "XYZ") for plan, ok in result["fixed"].items()):
            failures.append(name + " fixed")
        expected = [False, False, nominal, nominal]
        if result["adaptive_feasible"] != expected:
            failures.append(name + " adaptive budgets")
        if (result["adaptive_depth"], result["adaptive_root"]) != (
            (2, "X") if nominal else (None, None)
        ):
            failures.append(name + " depth or root")
    table = cases["nominal"]["conditional"]
    if table["H00,H01"]["Y"] != ["H00", "H01"] or table["H10,H11"]["Z"] != ["H10", "H11"]:
        failures.append("nominal second observations")
    print(json.dumps(dict(cases=cases, failures=failures, passed=not failures), sort_keys=True))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
