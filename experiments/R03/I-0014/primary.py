"""I-0014. Exact analytic voltage bands and minimax observation choice."""

from fractions import Fraction as F
from itertools import product
import json
import sys


MODELS = {"A": (F("3.06"), F("0.1")), "B": (F("3.12"), F("0.2"))}
SLOPE = F("0.9")
STATES = tuple(map(F, ("0.25", "0.50", "0.75")))
CURRENTS = tuple(map(F, ("0.60", "0.90", "1.20", "1.50", "1.80")))
SIGMAS = tuple(map(F, ("0.005", "0.030", "0.080")))
EPSILONS = tuple(map(F, ("0", "0.025", "0.10")))
LAMBDAS = (F(1), F(8))
FIXED = (F("0.50"), F("1.20"))


def classify(bands, voltage):
    matches = [model for model, (lo, hi) in bands.items() if lo <= voltage <= hi]
    if not matches:
        return "inconsistent"
    return matches[0] if len(matches) == 1 else "ambiguous"


def measure(z, current, sigma, epsilon, weight):
    cost = weight * (F("0.10") + (current - F("0.60")) / 5 + z / 10)
    row = {"action": f"{z},{current}", "z": z, "current_A": current,
           "feasible": False, "cost": cost, "score": None, "guarantee": None}
    if z - epsilon < 0 or z + epsilon > 1:
        return dict(row, reason="state outside domain")

    center = {m: u + SLOPE * z - current * r for m, (u, r) in MODELS.items()}
    # Increasing affine voltage attains its minimum at the lowest true SOC.
    # The recording error has no effect on physical cutoff.
    worst_true = min(center.values()) - SLOPE * epsilon
    row["min_true_V"] = worst_true
    if worst_true <= 3:
        return dict(row, reason="possible cutoff")

    # The continuous image of the nuisance rectangle is a closed interval.
    # Any common point defeats a guarantee, even a single shared endpoint.
    radius = SLOPE * epsilon + sigma
    bands = {m: (v - radius, v + radius) for m, v in center.items()}
    gap = abs(center["A"] - center["B"]) - 2 * radius
    guarantee = int(gap > 0)
    return dict(row, feasible=True, guarantee=guarantee, score=guarantee - cost,
                bands_V=bands, signed_gap_V=gap)


def rank(actions):
    # Input order encodes priority: abstain, then lower current, then lower z.
    allowed = [row for row in actions if row["feasible"]]
    score = max(row["score"] for row in allowed)
    tied = [row["action"] for row in allowed if row["score"] == score]
    return score, tied


def scenario(sigma, epsilon, weight):
    abstain = dict(action="abstain", feasible=True, guarantee=0, cost=F(0), score=F(0))
    actions = [abstain]
    for current, z in product(CURRENTS, STATES):
        actions.append(measure(z, current, sigma, epsilon, weight))
    score, ties = rank(actions)
    fixed = measure(*FIXED, sigma, epsilon, weight)
    optional, optional_ties = rank([abstain, fixed])
    return {"sigma": sigma, "epsilon": epsilon, "lambda": weight,
            "actions": actions, "score": score, "ties": ties, "winner": ties[0],
            "fixed_feasible": fixed["feasible"], "fixed_score": fixed["score"],
            "optional_score": optional, "optional_winner": optional_ties[0],
            "regret": score - optional,
            "fixed_regret": score - fixed["score"] if fixed["feasible"] else None}


def controls():
    z, current = FIXED
    identical = measure(z, F("0.60"), F("0.005"), F(0), F(1))
    touching = measure(z, current, F("0.030"), F(0), F(1))
    separate = measure(z, current, F("0.005"), F(0), F(1))
    # Off-grid error width puts B exactly at 3 V at its worst true SOC.
    boundary = measure(F("0.25"), F("1.50"), F("0.005"), F("0.05"), F(1))
    return {
        "identical": (identical["bands_V"]["A"] == identical["bands_V"]["B"]
                      and identical["guarantee"] == 0
                      and classify(identical["bands_V"], F("3.45")) == "ambiguous"),
        "touching": (touching["signed_gap_V"] == 0 and touching["guarantee"] == 0
                     and classify(touching["bands_V"], F("3.36")) == "ambiguous"),
        "separated": (separate["guarantee"] == 1
                      and classify(separate["bands_V"], F("3.39")) == "A"
                      and classify(separate["bands_V"], F("3.33")) == "B"),
        "inconsistent": classify(separate["bands_V"], F("4.00")) == "inconsistent",
        "infeasible_boundary": (boundary["min_true_V"] == 3 and not boundary["feasible"]
                                and boundary["score"] is None),
    }


def main():
    checks = controls()
    rows = [scenario(*key) for key in product(SIGMAS, EPSILONS, LAMBDAS)]
    checks["coverage"] = len(rows) == 18 and all(len(r["actions"]) == 16 for r in rows)
    checks["strict_improvement"] = any(r["regret"] > 0 for r in rows)
    checks["optional_dominated_or_tied"] = all(r["regret"] >= 0 for r in rows)
    checks["high_uncertainty_abstention"] = any(
        r["winner"] == "abstain" and r["sigma"] == max(SIGMAS)
        and r["epsilon"] == max(EPSILONS) and r["lambda"] == min(LAMBDAS) for r in rows)
    checks["high_cost_abstention"] = any(
        r["winner"] == "abstain" and r["lambda"] == max(LAMBDAS)
        and r["sigma"] == min(SIGMAS) and r["epsilon"] == min(EPSILONS) for r in rows)
    failures = [name for name, passed in checks.items() if not passed]
    report = dict(passed=not failures, failures=failures, checks=checks, scenarios=rows)
    print(json.dumps(report, default=str, sort_keys=True, indent=2, allow_nan=False))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
