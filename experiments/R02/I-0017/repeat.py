"""I-0017 exact rational enclosures, independent of floating-point estimates."""

import json
import sys
from fractions import Fraction as F


Q = F(1, 2)
WIDTH = F(1, 10**8)
LIBRARY = ((1, 1), (4, 4))
RELAXED = (1, 4)
ADDED = (1, 2)


def survival(x):
    """Enclose exp(-x) by raising odd and even Taylor sums to a positive power."""
    if x < 0:
        raise ValueError("Negative argument outside protocol")
    n = max(1, (x.numerator + x.denominator - 1) // x.denominator)
    y = x / n
    # 0 <= y <= 1, so successive absolute terms decrease to zero.
    term = total = F(1)
    for k in range(1, 19):
        term *= -y / k
        total += term
    hi = total
    lo = total - term * y / 19
    if not 0 <= lo <= hi <= 1:
        raise ArithmeticError("Invalid Taylor enclosure")
    return lo**n, hi**n


def bounds(h, l, b):
    s_lo, s_hi = survival(h * l)
    tail_lo, tail_hi = survival(F(b))
    # S*(1-exp(-b)) increases with S and decreases with the retained tail.
    upper_lo = s_lo * (1 - tail_hi)
    upper_hi = s_hi * (1 - tail_lo)
    # For p=P0, stock in units of W0 is S-q*t/d. Capability minus
    # demand in W0/d therefore falls with slope -b*q in t/d.
    margin_lo = b * (s_lo - Q) - Q
    margin_hi = b * (s_hi - Q) - Q
    return dict(h_ratio=float(h), l=l, b=b, upper_lo=str(upper_lo),
                upper_hi=str(upper_hi), margin_lo=str(margin_lo),
                margin_hi=str(margin_hi), excluded=upper_hi < Q,
                witness=margin_lo >= 0)


def main():
    cases, failures, predictions = [], [], {}
    for h in (F(1, 4), F(1, 2)):
        rows = {}
        for pair in (*LIBRARY, RELAXED, ADDED):
            row = rows[pair] = bounds(h, *pair)
            cases.append(row)
            for name in ("upper", "margin"):
                width = F(row[name + "_hi"]) - F(row[name + "_lo"])
                if not 0 <= width <= WIDTH:
                    failures.append(f"Invalid {name} width for {h} {pair}")
            if row["witness"] and row["excluded"]:
                failures.append(f"Inconsistent certificates for {h} {pair}")
        base_excluded = all(rows[key]["excluded"] for key in LIBRARY)
        predictions[f"base_excluded_{h}"] = base_excluded
        if h == F(1, 4):
            predictions["relaxed_witness_1/4"] = rows[RELAXED]["witness"]
            predictions["added_witness_1/4"] = rows[ADDED]["witness"]
        else:
            predictions["expanded_excluded_by_gross_bound_1/2"] = (
                base_excluded and rows[ADDED]["excluded"]
            )
    # Keep unsuccessful predictions distinct from failed arithmetic checks.
    report = dict(cases=cases, predictions=predictions, failures=failures,
                  arithmetic_ok=not failures, passed=not failures and all(predictions.values()),
                  margin_unit="W0/d", taylor_degrees=[18, 19])
    print(json.dumps(report, sort_keys=True, allow_nan=False))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
