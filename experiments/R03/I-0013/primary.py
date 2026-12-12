"""I-0013 synthetic current controls and constant-power SOC quadrature."""

import json
import math
import sys


CAPACITY_C = 3 * 3600
POWER_W = 2.16
CUTOFF_V = 3.0
ROUTES = {"A": (3.06, 0.1), "B": (3.12, 0.2)}
EXPECTED_Z = {"A": 1 / 75, "B": 2 / 75}
CURRENT_A = 0.60
SECOND_A = 1.20


def voltage(route, z, current):
    base, resistance = ROUTES[route]
    return base + 0.9 * z - current * resistance


def at_power(route, z):
    base, resistance = ROUTES[route]
    u = base + 0.9 * z
    disc = u * u - 4 * resistance * POWER_W
    if disc <= 0:
        raise ArithmeticError("unexpected fold or infeasible state")
    current = 2 * POWER_W / (u + math.sqrt(disc))
    return current, voltage(route, z, current)


def cutoff(route):
    # U and high-branch V increase with z. Positive D at zero excludes
    # a fold everywhere. A bracketed voltage event precedes empty.
    stopped, live = 0.0, 1.0
    if not at_power(route, stopped)[1] < CUTOFF_V < at_power(route, live)[1]:
        raise ArithmeticError("missing interior voltage event")
    for _ in range(50):
        middle = (stopped + live) / 2
        if at_power(route, middle)[1] <= CUTOFF_V:
            stopped = middle
        else:
            live = middle
    if not at_power(route, stopped)[1] <= CUTOFF_V < at_power(route, live)[1]:
        raise ArithmeticError("lost voltage bracket")
    return stopped, live


def quadrature(route, end, intervals):
    """Composite Simpson rule, integrating from the live endpoint to full."""
    dz = (1 - end) / intervals
    times, energies = [], []
    for j in range(intervals + 1):
        current, terminal = at_power(route, end + j * dz)
        weight = 1 if j in (0, intervals) else (4 if j % 2 else 2)
        # dt/dz in magnitude is Q_C / I. Work per unit SOC is Q_C V.
        times.append(weight * CAPACITY_C / current)
        energies.append(weight * CAPACITY_C * terminal)
    duration = math.fsum(times) * dz / 3
    output = math.fsum(energies) * dz / 3
    return dict(intervals=intervals, duration_s=duration, out_J=output,
                power_balance_J=output - POWER_W * duration)


def constant_power(route):
    stopped, end = cutoff(route)
    rows = [quadrature(route, end, n) for n in (64, 128, 256)]
    return dict(event="voltage cutoff", z_end=end, bracket_z=[stopped, end],
                bisections=50, refinements=rows, **rows[-1])


def recover(first, second):
    z1, i1, v1 = first
    z2, i2, v2 = second
    if z1 != z2:
        return dict(status="abstain", reason="unmatched_state")
    if i1 == i2:
        return dict(status="abstain", reason="repeated_current")
    resistance = (v1 - v2) / (i2 - i1)
    return dict(status="identified", U_V=v1 + i1 * resistance, R_ohm=resistance)


def observation(route, z, current):
    return z, current, voltage(route, z, current)


def admissibility(predictions, radius):
    bands = {name: [v - radius, v + radius] for name, v in predictions.items()}
    left = max(lo for lo, _ in bands.values())
    right = min(hi for _, hi in bands.values())
    midpoint = math.fsum(predictions.values()) / 2
    candidates = [name for name, (lo, hi) in bands.items() if lo <= midpoint <= hi]
    return dict(radius_V=radius, bands_V=bands, midpoint_V=midpoint,
                overlap_V=[left, right] if left <= right else None,
                candidates=candidates, count=len(candidates),
                status="identified" if len(candidates) == 1 else "abstain")


def main():
    failures = []
    grid, routes, recovery, predictions = [], {}, {}, {}
    for index in range(101):
        z = index / 100
        values = {r: voltage(r, z, CURRENT_A) for r in ROUTES}
        t = CAPACITY_C * (1 - z) / CURRENT_A  # common to both at fixed current
        grid.append(dict(z=z, duration_s=t, voltage_V=values))
        if (max(abs(v - (3 + 0.9 * z)) for v in values.values()) > 1e-12
                or abs(values["A"] - values["B"]) > 1e-12
                or abs(t - 18000 * (1 - z)) > 1e-8):
            failures.append(["current_grid", index])

    for name, (base, resistance) in ROUTES.items():
        first = observation(name, 0.5, CURRENT_A)
        second = observation(name, 0.5, SECOND_A)
        predictions[name] = second[2]
        fit = recover(first, second)
        repeated = recover(first, first)
        unmatched = recover(first, observation(name, 0.6, SECOND_A))
        recovery[name] = dict(matched=fit, repeated=repeated, unmatched=unmatched,
                              first_V=first[2], second_V=second[2])
        if (fit["status"] != "identified" or abs(fit["U_V"] - (base + 0.45)) > 1e-10
                or abs(fit["R_ohm"] - resistance) > 1e-10
                or repeated != dict(status="abstain", reason="repeated_current")
                or unmatched != dict(status="abstain", reason="unmatched_state")):
            failures.append(["recovery", name])
        try:
            row = routes[name] = constant_power(name)
        except ArithmeticError as error:
            failures.append(["constant_power", name, str(error)])
            continue
        if abs(row["z_end"] - EXPECTED_Z[name]) > 1e-5:
            failures.append(["cutoff", name])
        for run in row["refinements"]:
            if not (run["duration_s"] > 0 and run["out_J"] > 0
                    and abs(run["power_balance_J"]) <= 0.5
                    and abs(run["duration_s"] - row["duration_s"]) <= 0.1
                    and abs(run["out_J"] - row["out_J"]) <= 0.5):
                failures.append(["quadrature", name, run["intervals"]])
    if len(routes) == 2:
        for key in ("duration_s", "out_J"):
            if not routes["A"][key] > routes["B"][key]:
                failures.append(["ordering", key])
    gap = predictions["A"] - predictions["B"]
    if abs(gap - 0.06) > 1e-12:
        failures.append(["second_voltage_gap"])
    narrow, wide = [admissibility(predictions, r) for r in (0.01, 0.04)]
    if narrow["overlap_V"] is not None or narrow["candidates"]:
        failures.append(["disjoint_bands"])
    if wide["overlap_V"] is None or wide["candidates"] != ["A", "B"] or wide["status"] != "abstain":
        failures.append(["ambiguous_bands"])
    report = dict(passed=not failures, failures=failures, routes=routes,
                  current_grid=grid, current_A=CURRENT_A, current_event="empty at cutoff",
                  recovery=recovery, second_A=SECOND_A, second_z=0.5, gap_V=gap,
                  admissibility=[narrow, wide])
    print(json.dumps(report, allow_nan=False, sort_keys=True, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
