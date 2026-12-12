"""I-0013 independent analytic comparator in loaded voltage coordinates."""

import json
import math
import sys


Q_C = 3 * 3600
POWER = 2.16
STOP = 3.0
SLOPE = 0.9
ROUTES = {"A": (3.06, 0.1), "B": (3.12, 0.2)}


def power_case(base, resistance):
    # U = V + RP/V increases strictly with V above sqrt(RP).
    # At decreasing z the larger of v_empty and STOP is reached first
    # unless the fold intervenes. Check this regime for these two fixtures.
    rp = resistance * POWER
    u0 = base + SLOPE
    v0 = (u0 + math.sqrt(u0**2 - 4 * rp)) / 2
    if not v0 > STOP > math.sqrt(rp):
        raise ArithmeticError("Cutoff outside the intended high-voltage branch")
    ue = STOP + rp / STOP
    end = (ue - base) / SLOPE
    if not 0 < end < 1:
        raise ArithmeticError("No interior voltage cutoff")

    # Integrate in reverse traversal order, from STOP to v0.
    # dz/dV = (1 - RP/V²)/SLOPE and |dt/dz| = Q_C V/P.
    log_ratio = math.log(v0 / STOP)
    seconds = Q_C / (POWER * SLOPE) * (
        (v0**2 - STOP**2) / 2 - rp * log_ratio
    )
    # Independent work ledger: integral of Q_C U dz less Q_C R I dz.
    source = Q_C * (1 - end) * (u0 + ue) / 2
    heat = Q_C * rp / SLOPE * (
        log_ratio + rp / 2 * (1 / v0**2 - 1 / STOP**2)
    )
    out = source - heat
    return dict(event="voltage cutoff", z_end=end, duration_s=seconds,
                out_J=out, source_J=source, heat_J=heat,
                work_error_J=out - POWER * seconds)


def observe(route, z, current):
    base, resistance = ROUTES[route]
    return z, current, base + SLOPE * z - resistance * current


def identify(first, second):
    z1, i1, v1 = first
    z2, i2, v2 = second
    if z1 != z2 or i1 == i2:
        return None
    r = (v1 - v2) / (i2 - i1)
    return {"R_ohm": r, "U_V": v1 + r * i1}


def main():
    failures, routes, identification = [], {}, {}

    def check(ok, label):
        if not ok:
            failures.append(label)

    max_v = max_t = 0.0
    for j in range(101):
        z = j / 100
        volts = [observe(key, z, 0.60)[2] for key in ROUTES]
        times = [Q_C * (1 - z) / 0.60 for _ in ROUTES]
        for values, expected, limit, unit in (
            (volts, 3 + SLOPE * z, 1e-12, "V"),
            (times, 18000 * (1 - z), 1e-8, "s"),
        ):
            error = max(values + [expected]) - min(values + [expected])
            check(error <= limit, f"grid {j} {unit}")
            if unit == "V":
                max_v = max(max_v, error)
            else:
                max_t = max(max_t, error)

    second_v = {}
    for key, (base, r) in ROUTES.items():
        try:
            row = routes[key] = power_case(base, r)
            predicted = {"A": 1 / 75, "B": 2 / 75}[key]
            check(abs(row["z_end"] - predicted) <= 1e-5, key + " position")
            check(row["duration_s"] > 0, key + " duration")
            check(abs(row["work_error_J"]) <= 0.5, key + " work")
        except (ValueError, ArithmeticError) as error:
            failures.append(f"{key} {error}")
        one = observe(key, 0.5, 0.60)
        two = observe(key, 0.5, 1.20)
        second_v[key] = two[2]
        recovered = identify(one, two)
        repeated = identify(one, one)
        unmatched = identify(one, observe(key, 0.6, 1.20))
        identification[key] = dict(recovered=recovered, repeated=repeated, unmatched=unmatched)
        check(recovered is not None and abs(recovered["R_ohm"] - r) <= 1e-10
              and abs(recovered["U_V"] - base - SLOPE * 0.5) <= 1e-10, key + " recovery")
        check(repeated is None and unmatched is None, key + " abstention")

    for field in ("duration_s", "out_J"):
        check(len(routes) == 2 and routes["A"][field] > routes["B"][field], field + " order")
    check(abs(second_v["A"] - second_v["B"] - 0.06) <= 1e-12, "second current")
    middle = sum(second_v.values()) / 2
    bands = {}
    for radius in (0.01, 0.04):
        lower = max(second_v.values()) - radius
        upper = min(second_v.values()) + radius
        overlap = [lower, upper] if lower <= upper else None
        admitted = [name for name, voltage in second_v.items() if abs(voltage - middle) <= radius]
        selected = admitted[0] if len(admitted) == 1 else None
        check(admitted == ([] if radius == 0.01 else ["A", "B"]), f"admissible {radius}")
        check((overlap is None) == (radius == 0.01) and selected is None, f"bands {radius}")
        bands[str(radius)] = dict(overlap_V=overlap, midpoint_admits=admitted,
                                  selected=selected, prediction_V={
                                      k: [v - radius, v + radius] for k, v in second_v.items()
                                  })
    report = dict(passed=not failures, failures=failures, routes=routes,
                  grid=dict(count=101, max_error_V=max_v, max_error_s=max_t,
                            event="empty and voltage cutoff"),
                  identification=identification, second_V=second_v,
                  midpoint_V=middle, bands=bands)
    print(json.dumps(report, allow_nan=False, sort_keys=True))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
