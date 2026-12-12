"""Exact support partitions and minimax attribution for synthetic I-0026."""

import json
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise


ACTIONS = "XYZ"


def nonempty_subsets(items):
    for size in range(1, len(items) + 1):
        yield from combinations(items, size)


def partitions(candidates, means, error, index):
    intervals = {h: (means[h][index] - error, means[h][index] + error)
                 for h in candidates}
    cuts = sorted({v for ends in intervals.values() for v in ends})
    # Membership is constant on each open cell. Endpoints are tested
    # separately because even a single touching value is admissible.
    probes = cuts + [(a + b) / 2 for a, b in pairwise(cuts)]
    reachable = set()
    for value in probes:
        survivors = tuple(h for h, (a, b) in intervals.items() if a <= value <= b)
        if survivors:
            reachable.add(survivors)
    return sorted(reachable)


def solve(error, last):
    means = {"H00": (0, 0, 0), "H01": (0, 1, 0),
             "H10": (1, 0, 0), "H11": (1, 0, last)}
    full = tuple(means)
    table = {state: {a: partitions(state, means, error, j)
                     for j, a in enumerate(ACTIONS)}
             for state in nonempty_subsets(full)}

    def fixed_guarantee(actions):
        states = {full}
        for action in actions:
            states = {child for state in states for child in table[state][action]}
        return all(len(state) == 1 for state in states)

    @cache
    def minimax(state, available):
        if len(state) == 1:
            return 0, None
        choices = []
        for action in available:
            remaining = available.replace(action, "")
            depths = [minimax(child, remaining)[0] for child in table[state][action]]
            if None not in depths:
                choices.append((1 + max(depths), action))
        return min(choices, default=(None, None))

    def policy(state, available):
        depth, action = minimax(state, available)
        if depth is None:
            return None
        if depth == 0:
            return state[0]
        remaining = available.replace(action, "")
        return dict(action=action, branches={
            ",".join(child): policy(child, remaining) for child in table[state][action]
        })

    fixed = {"".join(actions): fixed_guarantee(actions)
             for actions in nonempty_subsets(ACTIONS)}
    depth, root = minimax(full, ACTIONS)
    conditional = {
        ",".join(state): {a: sorted(",".join(child) for child in successors)
                          for a, successors in actions.items()}
        for state, actions in table.items()
    }
    return dict(partitions=conditional[",".join(full)], conditional_partitions=conditional,
                fixed=fixed, adaptive_depth=depth, adaptive_root=root,
                adaptive_feasible=[depth is not None and depth <= n for n in range(4)],
                adaptive_policy=policy(full, ACTIONS))


def main():
    cases = dict(nominal=solve(F("0.1"), F(1)), touching=solve(F("0.5"), F(1)),
                 held_out=solve(F("0.1"), F("0.15")))
    nominal = cases["nominal"]
    tree = nominal["adaptive_policy"] or {}
    branches = tree.get("branches", {})
    checks = {
        "fixed": [a for a, ok in nominal["fixed"].items() if ok] == ["XYZ"],
        "adaptive": nominal["adaptive_depth"] == 2 and nominal["adaptive_root"] == "X"
                    and nominal["adaptive_feasible"] == [False, False, True, True],
        "branching": {state: child.get("action") if isinstance(child, dict) else None
                      for state, child in branches.items()}
                     == {"H00,H01": "Y", "H10,H11": "Z"},
    }
    for name in ("touching", "held_out"):
        result = cases[name]
        checks[name] = (not any(result["fixed"].values())
                        and not any(result["adaptive_feasible"])
                        and result["adaptive_root"] is None)
    print(json.dumps(dict(passed=all(checks.values()), cases=cases, checks=checks),
                     sort_keys=True))


if __name__ == "__main__":
    main()
