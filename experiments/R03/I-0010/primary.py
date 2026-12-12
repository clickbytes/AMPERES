"""I-0010. Guarded elapsed-time RK4 with independently bracketed stop state."""

import json
import math
from typing import NamedTuple


CAPACITY_C = 3600 * 3
P_OUT = 2.16
STEPS_S = (4.0, 1.0, 0.25)
END_TOL_S = 1e-8
MAX_STEPS = 200000
INTEGRALS = ("charge_C", "cell_J", "out_J", "source_J", "heat_J", "aux_J", "conversion_J")


class Fixture(NamedTuple):
    base: float
    slope: float
    resistance: float
    cutoff: float
    eta: float = 1.0
    aux: float = 0.0


CASES = {
    "ideal": Fixture(3.6, 0, 0, 2),
    "resistive": Fixture(3.6, 0, 0.1, 2),
    "voltage": Fixture(2.8, 1.4, 0.1, 3),
    "fold": Fixture(2.6, 1.6, 1, 1.2),
    "onset": Fixture(3.6, 0, 0.1, 3.55),
    "infeasible": Fixture(2.5, 0, 1, 1),
    "device": Fixture(3.6, 0, 0.1, 2, 0.9, 0.12),
    "invalid": Fixture(3.6, 0, 0.1, 2, 0, 0.12),
}
EXPECTED = {"ideal": "empty", "resistive": "empty", "voltage": "voltage cutoff",
            "fold": "fold", "onset": "voltage cutoff", "infeasible": "infeasible",
            "device": "empty", "invalid": "invalid"}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def first_event(f, power):
    def stop(z):
        u = f.base + f.slope * z
        discriminant = u * u - 4 * f.resistance * power
        if discriminant <= 0:
            return "infeasible" if z == 1 and discriminant < 0 else "fold"
        if (u + math.sqrt(discriminant)) / 2 <= f.cutoff:
            return "voltage cutoff"
        return "empty" if z == 0 else None

    initial = stop(1.0)
    if initial:
        return initial, 1.0, 1.0
    # U and high-branch V decrease or stay fixed as SOC falls. The stopped
    # region is therefore a prefix of [0,1] in increasing SOC order.
    stopped, live = 0.0, 1.0
    for _ in range(50):
        mid = (stopped + live) / 2
        if stop(mid):
            stopped = mid
        else:
            live = mid
    require(stop(stopped) and not stop(live), "lost event bracket")
    return stop(stopped), stopped, live


def integrate(f, dt_max):
    if not (0 < f.eta <= 1 and f.aux >= 0 and f.base > 0 and f.slope >= 0
            and f.resistance >= 0 and P_OUT > 0 and all(map(math.isfinite, f))):
        return dict(event="invalid", duration_s=None, z_end=None, **dict.fromkeys(INTEGRALS))
    power = P_OUT / f.eta + f.aux
    event, stopped, live = first_event(f, power)

    def rates(z):
        require(live <= z <= 1, "RK stage crossed the stop bracket")
        u = f.base + f.slope * z
        i = 2 * power / (u + math.sqrt(u * u - 4 * f.resistance * power))
        v = u - i * f.resistance
        return (i, v * i, P_OUT, u * i, i * i * f.resistance, f.aux, P_OUT / f.eta - P_OUT)

    z, t = 1.0, 0.0
    totals = [0.0] * len(INTEGRALS)
    # On the live branch P/U(1) <= I <= 2P/U(0). Bound every provisional
    # state before advancing time. Credit only completed steps on the live side.
    i_min = power / (f.base + f.slope)
    i_max = 2 * power / f.base
    for steps in range(MAX_STEPS):
        remaining_bound = CAPACITY_C * (z - stopped) / i_min
        if remaining_bound <= END_TOL_S:
            break
        dt = min(dt_max, 0.9 * CAPACITY_C * (z - live) / i_max)
        require(t + dt > t, "time step stalled")
        a = rates(z)
        b = rates(z - dt * a[0] / (2 * CAPACITY_C))
        c = rates(z - dt * b[0] / (2 * CAPACITY_C))
        d = rates(z - dt * c[0] / CAPACITY_C)
        delta = [dt * (x + 2 * y + 2 * w + v) / 6 for x, y, w, v in zip(a, b, c, d)]
        next_z = z - delta[0] / CAPACITY_C
        require(live <= next_z < z, "invalid state step")
        z, t = next_z, t + dt
        for j, value in enumerate(delta):
            totals[j] += value
    else:
        raise ArithmeticError("time step cap reached")

    result = dict(zip(INTEGRALS, totals))
    charge, cell, out, source, heat, aux, conversion = totals
    result.update(event=event, duration_s=t, z_end=z, steps=steps,
                  event_bracket_z=[stopped, live], local_tail_bound_s=remaining_bound,
                  charge_error_C=charge - CAPACITY_C * (1 - z),
                  cell_error_J=source - cell - heat,
                  device_error_J=cell - out - aux - conversion)
    if f.slope == 0 and event == "empty":
        result["exact_duration_s"] = CAPACITY_C / rates(1.0)[0]
    return result


def assess(name, runs):
    final = runs[-1]
    for row in runs:
        require(row["event"] == EXPECTED[name], "event class mismatch")
        if name == "invalid":
            require(all(row[k] is None for k in (*INTEGRALS, "duration_s", "z_end")),
                    "invalid input credited")
            continue
        if name in ("infeasible", "onset"):
            require(row["duration_s"] == 0 and all(row[k] == 0 for k in INTEGRALS),
                    "initial stop credited")
        else:
            require(row["duration_s"] > 0 and row["out_J"] > 0, "missing delivery")
        require(abs(row["charge_error_C"]) <= 0.01 and abs(row["cell_error_J"]) <= 0.5
                and abs(row["device_error_J"]) <= 0.5, "ledger imbalance")
        require(abs(row["z_end"] - row["event_bracket_z"][0]) <= 1e-5, "event location")
        if "exact_duration_s" in row:
            require(abs(row["duration_s"] - row["exact_duration_s"]) <= 0.1, "constant case")
        if name == "ideal":
            require(abs(row["duration_s"] - 18000) <= 0.1, "ideal duration")
        for key in ("duration_s", "z_end", *INTEGRALS):
            limit = {"duration_s": 0.1, "z_end": 1e-5, "charge_C": 0.01}.get(key, 0.5)
            require(abs(row[key] - final[key]) <= limit, f"refinement mismatch: {key}")


def main():
    report = {}
    for name, fixture in CASES.items():
        runs = []
        try:
            for step in STEPS_S:
                runs.append(dict(max_step_s=step, **integrate(fixture, step)))
            assess(name, runs)
            report[name] = dict(**runs[-1], refinements=runs, passed=True)
        except (ArithmeticError, ValueError) as error:
            report[name] = dict(passed=False, failure=str(error), refinements=runs)
    print(json.dumps(report, sort_keys=True, allow_nan=False, indent=2))
    return 0 if report.keys() == EXPECTED.keys() and all(r["passed"] for r in report.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
