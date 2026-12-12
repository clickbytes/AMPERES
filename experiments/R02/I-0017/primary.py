"""I-0017. Gross work exclusion and constant-power endpoint witnesses.

Let x=t/d during service and w_i=W_i/W0. The number l is the hold rate
times d. Each module starts service at s_i=f_i exp(-l_i h/d). With
0 <= p_i d/W0 <= b_i w_i and no transfers, w_i' >= -b_i w_i. Thus

    (exp(b_i x) w_i)' = exp(b_i x) (w_i' + b_i w_i) >= 0.

Integrating over x in [0,1] gives w_i(1) >= s_i exp(-b_i). This also
covers zero fractions and arbitrary admissible sharing almost everywhere.
The total delivered work divided by W0 is sum_i [s_i - w_i(1)], at most

    sum_i f_i exp(-l_i h/d) (1-exp(-b_i)).

The fractions are nonnegative and sum to one. The largest pure coefficient
therefore bounds the entire library. A strict shortfall below q excludes
the requested duty. A larger gross upper bound alone cannot certify it.

For a pure module at constant normalized power q, the required trajectory
is w(x)=s-qx. The margin b(s-qx)-q decreases at rate bq, so its minimum
is at x=1. A nonnegative endpoint margin guarantees positive remaining
stock and sufficient power throughout, including equality at the deadline.
A failed pure witness does not settle feasibility under power sharing.
"""

import json
import math
import sys


Q = 1 / 2  # P*d/W0
HOLDS = (1 / 4, 1 / 2)
BASE = ((1, 1), (4, 4))
RELAXED = (1, 4)
ADDED = (1, 2)
MODULES = (*BASE, RELAXED, ADDED)


def module(h_ratio, l, b):
    retained = math.exp(-l * h_ratio)
    upper = retained * -math.expm1(-b)
    initial_margin = b * retained - Q
    full_margin = b * (retained - Q) - Q
    stock_margin = retained - Q * (1 + 1 / b)
    if not (0 < upper < retained <= 1 and initial_margin > full_margin
            and math.isfinite(stock_margin)):
        raise ArithmeticError("invalid work bound or power margin")
    if (full_margin >= 0) != (stock_margin >= 0) or (full_margin >= 0 and upper < Q):
        raise ArithmeticError("inconsistent witness")
    return dict(h_ratio=h_ratio, l=l, b=b, upper=upper, retained=retained,
                initial_margin=initial_margin, full_margin=full_margin,
                stock_margin=stock_margin, strict_exclusion=upper < Q,
                witness=full_margin >= 0)


def summarize(h_ratio, name, members, rows):
    upper = max(rows[pair]["upper"] for pair in members)
    witnesses = [pair for pair in members if rows[pair]["witness"]]
    if upper < Q:
        status = "strict_exclusion"
    elif witnesses:
        status = "witness"
    else:
        # Report only what the frozen gross bound and positive witnesses
        # establish. The relaxed corner is never added to either library.
        status = "unresolved"
    return dict(h_ratio=h_ratio, name=name, members=members, upper=upper,
                upper_minus_q=upper - Q, witnesses=witnesses, status=status)


def main():
    cases, summaries, failures = [], [], []
    predictions = {}
    for h in HOLDS:
        rows = {}
        for pair in MODULES:
            try:
                rows[pair] = module(h, *pair)
                cases.append(rows[pair])
            except ArithmeticError as error:
                failures.append(dict(h_ratio=h, pair=pair, reason=str(error)))
        if len(rows) != len(MODULES):
            continue

        base = summarize(h, "base", BASE, rows)
        extended = summarize(h, "extended", (*BASE, ADDED), rows)
        corner = summarize(h, "relaxed_only", (RELAXED,), rows)
        summaries.extend((base, extended, corner))
        if h == 1 / 4:
            predictions["quarter_base_excluded_by_gross_bound"] = base["upper"] < Q
            predictions["quarter_relaxed_witness"] = rows[RELAXED]["witness"]
            predictions["quarter_added_witness"] = rows[ADDED]["witness"]
        else:
            predictions["half_base_excluded_by_gross_bound"] = base["upper"] < Q
            predictions["half_extended_excluded_by_gross_bound"] = extended["upper"] < Q

    complete = not failures and len(cases) == 8 and len(predictions) == 5
    failed_predictions = [key for key, value in predictions.items() if not value]
    report = dict(q=Q, cases=cases, summaries=summaries, predictions=predictions,
                  failed_predictions=failed_predictions, failures=failures,
                  computation_complete=complete,
                  predictions_passed=not failed_predictions if complete else None)
    print(json.dumps(report, allow_nan=False, sort_keys=True, indent=2))
    return 0 if complete else 1


if __name__ == "__main__":
    sys.exit(main())
