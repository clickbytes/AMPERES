"""I-0015 independent elapsed-time integration with bracketed event location."""

import json
import sys
from decimal import Decimal as D, getcontext
from itertools import product


getcontext().prec = 42
DEADLINE = D(3600)
P0 = D("2.16")
W0 = 2 * P0 * DEADLINE
SCHEMES = {
    "T": (1, D(0)), "U": (2, D(0)), "M": (4, D(0)),
    "A": (2, D("0.125")), "B": (4, D("0.25")), "C": (4, D("0.125")),
}
GRID = tuple(product((D(0), D("0.25")), (D(1), D("0.5")), (D(0), D("0.1"))))


def advance(w, dt, power, rate):
    """RK4 on stock and concurrent loss, with useful work metered separately."""
    l1 = rate * w
    l2 = rate * (w - dt * (power + l1) / 2)
    l3 = rate * (w - dt * (power + l2) / 2)
    l4 = rate * (w - dt * (power + l3))
    leakage = dt * (l1 + 2*l2 + 2*l3 + l4) / 6
    return w - dt * power - leakage, leakage


def service(w, b, power, rate, count):
    # Compare b W against P d to avoid rounding b/d at exact equality.
    required = power * DEADLINE
    t = lost = D(0)
    if b * w <= required:
        return t, lost, w, t
    dt = DEADLINE / count
    for _ in range(count):
        trial, increment = advance(w, dt, power, rate)
        if b * trial >= required:
            w, lost, t = trial, lost + increment, t + dt
            continue
        # The trial crosses the event. Recompute from the last accepted
        # state at every subdivision, never accumulating rejected steps.
        left, right = D(0), dt
        for _ in range(48):
            mid = (left + right) / 2
            stock, _loss = advance(w, mid, power, rate)
            if b * stock >= required:
                left = mid
            else:
                right = mid
            if right - left <= D("1e-8"):
                stock, increment = advance(w, left, power, rate)
                return t + left, lost + increment, stock, right - left
        raise ArithmeticError("Cutoff bisection did not converge")
    return t, lost, w, D(0)


def evaluate(scheme, h, p, m, probe):
    b, c = SCHEMES[scheme]
    hold_loss = W0 * (1 - (-h).exp())
    debit = c * W0
    power = P0 * p
    inputs = (W0 - hold_loss - debit, b, power, m / DEADLINE)
    coarse, _, _, _ = service(*inputs, 128)
    t, loss, residual, width = service(*inputs, 256)
    out = t * power
    error = hold_loss + debit + out + loss + residual - W0
    if abs(error) > D("0.5") or min(t, loss, residual) < 0:
        raise ArithmeticError("Energy balance or sign")
    if (t == DEADLINE) != (coarse == DEADLINE) or abs(t - coarse) > D("0.1"):
        raise ArithmeticError("Refinement disagreement")
    return dict(scheme=scheme, h_ratio=float(h), p_ratio=float(p), m=float(m), probe=probe,
                duration_s=float(t), full=t == DEADLINE, out_J=float(out), loss_J=float(loss),
                residual_J=float(residual), hold_loss_J=float(hold_loss), debit_J=float(debit),
                closure_error_J=float(error), bracket_width_s=float(width), coarse_s=float(coarse))


def main():
    cases, failures = [], []
    requests = [(s, h, p, m, "grid") for s in SCHEMES for h, p, m in GRID]
    requests.extend((s, D(0), D(8), D(0), "onset") for s in SCHEMES)
    requests.append(("T", D(0), D(1), D(0), "equality"))
    for args in requests:
        try:
            row = evaluate(*args)
            cases.append(row)
            if row["probe"] == "onset" and row["duration_s"] != 0:
                failures.append(f"Unexpected start {args}")
            if row["probe"] == "equality" and not row["full"]:
                failures.append("Deadline equality lost")
        except ArithmeticError as error:
            failures.append(f"{args} {error}")
    grid = {(r["scheme"], r["h_ratio"], r["p_ratio"], r["m"]): r
            for r in cases if r["probe"] == "grid"}
    if len(cases) != 55 or len(grid) != 48:
        failures.append("Incomplete cases")
    else:
        for scheme in ("A", "B", "C"):
            for h, p, m in GRID:
                key = (float(h), float(p), float(m))
                if grid[("M", *key)]["out_J"] < grid[(scheme, *key)]["out_J"]:
                    failures.append(f"Dominance {scheme} {key}")
        for scheme in ("T", "U", "A", "B", "C"):
            if grid[scheme, 0.25, 1, 0]["full"] != (scheme in ("U", "C")):
                failures.append(f"Quarter hold {scheme}")
        if grid["C", 0.25, 1, 0.1]["full"]:
            failures.append("Concurrent loss reversal")
    print(json.dumps(dict(passed=not failures, failures=failures, cases=cases),
                     sort_keys=True, allow_nan=False))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
