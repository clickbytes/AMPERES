"""Compare exact and numerical polarization state and energy ledgers."""

import json
import math
import sys


PARAMETERS = (3.7, 0.02, 0.04, 60.0)
PROFILE = ((20.0, 0.0), (75.0, 1.5), (25.0, -0.5), (180.0, 0.0))


def exact(p, duration, current, parameters):
    source_v, series, branch, tau = parameters
    equilibrium = branch * current
    transient = p - equilibrium
    decay = math.exp(-duration / tau)
    decay_area = -tau * math.expm1(-duration / tau)
    decay_squared_area = -tau * math.expm1(-2 * duration / tau) / 2
    integral = equilibrium * duration + transient * decay_area
    square_integral = (equilibrium ** 2 * duration + 2 * equilibrium * transient * decay_area
                       + transient ** 2 * decay_squared_area)
    source = source_v * current * duration
    series_heat = series * current ** 2 * duration
    return (current * duration / 3600, equilibrium + transient * decay, source,
            source - series_heat - current * integral, series_heat, square_integral / branch)


def numerical(p, duration, current, parameters, maximum_step):
    source_v, series, branch, tau = parameters
    values = (0, p, 0, 0, 0, 0)
    if duration == 0:
        return values
    count = math.ceil(duration / maximum_step)
    step = duration / count

    def derivative(state):
        state_p = state[1]
        terminal_v = source_v - series * current - state_p
        return (current / 3600, (branch * current - state_p) / tau,
                source_v * current, terminal_v * current, series * current ** 2,
                state_p ** 2 / branch)

    def advance(state, rate, dt):
        return tuple(v + dt * s for v, s in zip(state, rate))

    for _ in range(count):
        a = derivative(values)
        b = derivative(advance(values, a, step / 2))
        c = derivative(advance(values, b, step / 2))
        d = derivative(advance(values, c, step))
        rate = [(i + 2 * j + 2 * k + m) / 6 for i, j, k, m in zip(a, b, c, d)]
        values = advance(values, rate, step)
    return values


def simulate(method, p, parameters, profile, step=1):
    source_v, series, branch, tau = parameters
    if (not all(math.isfinite(x) for x in (*parameters, p, step))
            or series < 0 or branch <= 0 or tau <= 0 or step <= 0):
        raise ValueError("Invalid parameters, state or step for the positive-branch ledger")
    previous_current = 0
    results = []
    for duration, current in profile:
        if not math.isfinite(current) or not math.isfinite(duration) or duration < 0:
            raise ValueError("Invalid profile segment")
        jump = (source_v - series * current - p) - (source_v - series * previous_current - p)
        if not math.isclose(jump, -series * (current - previous_current), abs_tol=1e-14):
            raise ValueError("Voltage jump mismatch")
        q, end, source, terminal, heat0, heat1 = method(p, duration, current, parameters)
        storage_change = tau / (2 * branch) * (end ** 2 - p ** 2)
        residual = source - terminal - heat0 - heat1 - storage_change
        if min(heat0, heat1) < -1e-12:
            raise ValueError("Negative dissipative heat")
        results.append(dict(duration_s=duration, current_A=current, charge_Ah=q, initial_p_V=p,
                            final_p_V=end, jump_V=jump, source_J=source, terminal_J=terminal,
                            heat0_J=heat0, heat1_J=heat1, stored_change_J=storage_change, residual_J=residual))
        p, previous_current = end, current
    return results


def main():
    print(json.dumps({"python": sys.version.split()[0], "parameters": PARAMETERS, "profile": PROFILE}))
    histories = []
    for p0 in (0, 0.03):
        reference = simulate(exact, p0, PARAMETERS, PROFILE)
        comparisons = []
        for step in (1.0, 0.5):
            solution = simulate(lambda p, h, i, params: numerical(p, h, i, params, step),
                                p0, PARAMETERS, PROFILE, step)
            ledger = max(abs(a[field] - b[field]) for a, b in zip(reference, solution)
                         for field in ("source_J", "terminal_J", "heat0_J", "heat1_J", "stored_change_J"))
            state = max(abs(a["final_p_V"] - b["final_p_V"]) for a, b in zip(reference, solution))
            closure = max(abs(s["residual_J"]) for s in solution)
            comparisons.append(dict(step_s=step, max_ledger_error_J=ledger, max_state_error_V=state,
                                    max_closure_error_J=closure, segments=solution))
        print(json.dumps(dict(initial_p_V=p0, exact=reference, rk4=comparisons)), flush=True)
        fine = comparisons[-1]
        assert max(abs(s["residual_J"]) for s in reference) <= 1e-8
        assert fine["max_closure_error_J"] <= 1e-5 and fine["max_ledger_error_J"] <= 1e-5
        assert fine["max_state_error_V"] <= 1e-8
        assert fine["max_ledger_error_J"] <= comparisons[0]["max_ledger_error_J"]
        histories.append(reference)
    elapsed = 0
    for a, b in zip(*histories):
        elapsed += a["duration_s"]
        assert math.isclose(b["final_p_V"] - a["final_p_V"], 0.03 * math.exp(-elapsed / 60), abs_tol=1e-12)
    for method in (exact, lambda p, h, i, params: numerical(p, h, i, params, .5)):
        zero = simulate(method, 0, PARAMETERS, ((0, 1.5), (20, 0)))
        assert all(s["terminal_J"] == s["stored_change_J"] == s["final_p_V"] == 0 for s in zero)
    rejected = 0
    for params, step in (((3.7, .02, .04, 0), 1), ((3.7, -.02, .04, 60), 1),
                         ((3.7, .02, -.04, 60), 1), ((3.7, .02, .04, math.nan), 1), (PARAMETERS, 0)):
        try:
            simulate(exact, 0, params, PROFILE, step)
        except ValueError:
            rejected += 1
    assert rejected == 5
    print(json.dumps(dict(invalid_controls_rejected=rejected, controls_passed=True)), flush=True)


if __name__ == "__main__":
    main()
