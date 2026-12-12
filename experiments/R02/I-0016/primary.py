"""I-0015. Closed-form deadline and leakage controls for a fixed inventory."""

import json
import math
import sys
from itertools import product


D = 3600.0
P0 = 2.16
W0 = 2 * P0 * D
SCHEMES = {
    "T": (1, 0), "U": (2, 0), "M": (4, 0),
    "A": (2, 1 / 8), "B": (4, 1 / 4), "C": (4, 1 / 8),
}
HOLDS = (0, 1 / 4)
POWERS = (1, 1 / 2)
LEAKS = (0, 0.1)
BALANCE_J = 0.5


def forward(scheme, h_ratio, p_ratio, m, probe):
    b, c = SCHEMES[scheme]
    survival = math.exp(-h_ratio)
    start = survival - c
    q = p_ratio / 2  # P*d/W0, exactly representable for all frozen loads
    threshold = q / b
    # x = t/d, w = W/W0. Solve w' = -q - m*w with w(0) = start.
    # Full duty is w(1) >= threshold. Include equality at the deadline.
    factor = math.expm1(m) / m if m else 1.0
    required = q * (factor + math.exp(m) / b)
    full = start >= required
    if start <= threshold:
        x = 0.0
    elif full:
        x = 1.0
    elif m:
        # Solve w(x) = threshold before the deadline.
        x = math.log1p(m * (start - threshold) / (q + m * threshold)) / m
    else:
        x = (start - threshold) / q

    if m:
        decay = -math.expm1(-m * x)
        stock = start * math.exp(-m * x) - q * decay / m
        # Integral of m*w over dimensionless elapsed time.
        leak = start * decay - q * (x - decay / m)
    else:
        stock = start - q * x
        leak = 0.0
    duration = D * x
    output = P0 * p_ratio * duration
    hold_loss = -W0 * math.expm1(-h_ratio)
    debit = W0 * c
    loss = W0 * leak
    residual = W0 * stock
    closure = math.fsum([hold_loss, debit, output, loss, residual, -W0])
    return dict(scheme=scheme, h_ratio=h_ratio, p_ratio=p_ratio, m=m, probe=probe,
                duration_s=duration, full=full, out_J=output, loss_J=loss,
                residual_J=residual, hold_loss_J=hold_loss, debit_J=debit,
                closure_J=closure, deadline_margin=start - required,
                threshold_J=W0 * threshold)


def assess(row):
    if not all(math.isfinite(v) for v in row.values() if isinstance(v, (int, float))):
        return "nonfinite"
    if (abs(row["closure_J"]) > BALANCE_J
            or min(row[k] for k in ("out_J", "hold_loss_J", "debit_J",
                                     "loss_J", "residual_J")) < 0):
        return "energy balance"
    t = row["duration_s"]
    if not 0 <= t <= D or row["full"] != (t == D):
        return "deadline status"
    gap = row["residual_J"] - row["threshold_J"]
    if row["probe"] == "onset":
        if not ((gap == 0 if row["scheme"] == "M" else gap < 0) and t == row["out_J"] == row["loss_J"] == 0):
            return "no-start probe"
    elif row["probe"] == "equality":
        if not (row["deadline_margin"] == 0 and t == D and abs(gap) <= BALANCE_J):
            return "deadline equality probe"
    elif t <= 0 or (gap < -BALANCE_J if row["full"] else abs(gap) > BALANCE_J):
        return "capability at stop"
    return None


def main():
    grid = [(*key, "grid") for key in product(SCHEMES, HOLDS, POWERS, LEAKS)]
    probes = [(s, 0, 8, 0, "onset") for s in SCHEMES] + [("T", 0, 1, 0, "equality")]
    failures, cases, table = [], [], {}
    for key in grid + probes:
        try:
            row = forward(*key)
            problem = assess(row)
        except (ArithmeticError, ValueError) as error:
            failures.append([key, str(error)])
            continue
        if problem:
            failures.append([key, problem])
        cases.append(row)
        if row["probe"] == "grid":
            table[key[:-1]] = row

    if len(table) != 48 or len(cases) != 55:
        failures.append(["coverage"])
    else:
        # For common m and hold, smaller c increases w(x) at every x.
        # Larger b lowers q/b, so M cannot lose capability any earlier.
        for h, p, m in product(HOLDS, POWERS, LEAKS):
            upper = table["M", h, p, m]["out_J"]
            for name in ("A", "B", "C"):
                if upper < table[name, h, p, m]["out_J"]:
                    failures.append(["upper corner", name, h, p, m])
        for name, expected in (("T", False), ("U", True), ("A", False),
                               ("B", False), ("C", True)):
            if table[name, 1 / 4, 1, 0]["full"] != expected:
                failures.append(["hold contrast", name])
        if table["C", 1 / 4, 1, 0.1]["full"]:
            failures.append(["concurrent leakage", "C"])

    report = dict(passed=not failures, failures=failures, cases=cases)
    print(json.dumps(report, allow_nan=False, sort_keys=True, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
