"""Fit and evaluate the frozen 15 W loaded-voltage approximation."""

import math
import numpy as np


POWER_W = 15.0
CUTOFF_V = 3.2


def loaded_voltage(reference, current, resistance):
    a = reference + resistance * current
    discriminant = a * a - 4 * resistance * POWER_W
    return (a + np.sqrt(np.maximum(0, discriminant))) / 2, discriminant


def fit_resistance(charge, reference, current, target_charge, target_voltage):
    grid = np.arange(10, 61) / 100
    if grid[-1] > min(charge[-1], target_charge[-1]):
        raise ValueError("Insufficient common support for calibration")
    base = np.interp(grid, charge, reference)
    amps = np.interp(grid, charge, current)
    observed = np.interp(grid, target_charge, target_voltage)
    fits = []
    for candidate in range(101):
        resistance = candidate / 1000
        estimate, discriminant = loaded_voltage(base, amps, resistance)
        if np.all(discriminant >= 0):
            fits.append((float(np.sum((estimate - observed) ** 2)), resistance))
    if not fits:
        raise ValueError("No feasible resistance on the calibration grid")
    error, selected = min(fits)
    return selected, error, len(fits)


def duration(charge, reference, current, resistance, step):
    if not 0 < step <= .002:
        raise ValueError("Invalid integration step")
    # Include source interpolation breakpoints so a down-and-up excursion
    # cannot be hidden between successive regular integration points.
    grid = np.unique(np.concatenate((np.arange(0, charge[-1], step), charge)))
    base = np.interp(grid, charge, reference)
    amps = np.interp(grid, charge, current)
    voltage, discriminant = loaded_voltage(base, amps, resistance)
    failures = np.flatnonzero((voltage <= CUTOFF_V) | (discriminant < 0))
    if not len(failures):
        return dict(event="outside_support", time_s=None, supported_Ah=float(charge[-1]))
    hi_idx = int(failures[0])
    if hi_idx == 0:
        return dict(event="infeasible_at_origin", time_s=None)
    lo, hi = map(float, grid[hi_idx-1:hi_idx+1])

    def at(q):
        return loaded_voltage(float(np.interp(q, charge, reference)),
                              float(np.interp(q, charge, current)), resistance)

    for _ in range(32):
        middle = (lo + hi) / 2
        v, d = at(middle)
        if d < 0 or v <= CUTOFF_V:
            hi = middle
        else:
            lo = middle
    stop = (lo + hi) / 2
    final_v, _ = at(stop)
    _, final_discriminant = at(hi)
    points = np.append(grid[:hi_idx], stop)
    values = np.append(voltage[:hi_idx], final_v)
    seconds = float(np.sum(np.diff(points) * (values[:-1] + values[1:]) / 2) * 3600 / POWER_W)
    return dict(event="loadability" if final_discriminant < 0 else "voltage_cutoff",
                time_s=seconds, cutoff_Ah=stop, bracket_Ah=[lo, hi], voltage_V=float(final_v))


def fixture():
    axis = np.array([0., .5, 1.])
    constant = np.full(3, 4.)
    amps = np.full(3, 1.)
    v, d = loaded_voltage(constant, amps, 0)
    assert np.all(v == 4) and np.all(d == 16)
    assert duration(axis, constant, amps, 0, .002)["event"] == "outside_support"
    v, d = loaded_voltage(4., 1., .05)
    assert d > 0 and math.isclose(v, 4 - .05 * (POWER_W / v - 1), abs_tol=1e-12)
    slope = np.array([4., 3.5, 3.])
    result = duration(axis, slope, amps, 0, .002)
    assert result["event"] == "voltage_cutoff"
    assert abs(result["cutoff_Ah"] - .8) < 1e-9 and abs(result["time_s"] - 691.2) < 1e-6
