"""Compare two cross-current predictors on a fixed charge grid."""

import bisect
import csv
import hashlib
import io
import json
import math
import statistics


EXPECTED = (
    "c4bbeef4d25f29ca83d67eb6061fc79e63867b7d72069b73d9bc0a86c6628b73",
    "3b535a28a9596b228576958269941f1a29bad8314e014e8607eb29deeba8e7ec",
)


def load(data):
    rows = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    times, charge, voltage, temperature = [], [], [], []
    previous_current = None
    for row in rows:
        time = float(row["Time (s)"])
        current = -float(row["Current (mA)"]) / 1000
        volts = float(row["Voltage (V)"])
        temp = float(row["Temperature (degC)"])
        if not all(map(math.isfinite, (time, current, volts, temp))) or current <= 0:
            raise ValueError("Invalid discharge sample")
        if times and time <= times[-1]:
            raise ValueError("Non-increasing time")
        increment = (time - times[-1]) * (current + previous_current) / 7200 if times else 0
        total = charge[-1] + increment if times else 0
        if times and total <= charge[-1]:
            raise ValueError("Non-increasing integrated charge")
        times.append(time)
        charge.append(total)
        voltage.append(volts)
        temperature.append(temp)
        previous_current = current
    if len(times) < 2:
        raise ValueError("Insufficient samples")
    return times[0], charge, voltage, temperature


def interpolate(x, y, grid):
    if grid[0] < x[0] or grid[-1] > x[-1]:
        raise ValueError("The fixed evaluation grid is outside the common charge range")
    result = []
    for point in grid:
        hi = max(1, bisect.bisect_left(x, point))
        lo = hi - 1
        alpha = (point - x[lo]) / (x[hi] - x[lo])
        result.append(y[lo] + alpha * (y[hi] - y[lo]))
    return result


def interpolate_sweep(x, y, grid):
    before = 0
    result = []
    for point in grid:
        while x[before + 1] < point:
            before += 1
        left, right = x[before:before + 2]
        result.append(((right - point) * y[before] + (point - left) * y[before + 1]) / (right - left))
    return result


def metrics(errors):
    return dict(bias_V=statistics.fmean(errors), mae_V=statistics.fmean(map(abs, errors)),
                rmse_V=math.sqrt(statistics.fmean(e * e for e in errors)),
                max_error_V=max(map(abs, errors)))


def compare(raw_pair):
    if tuple(hashlib.sha256(data).hexdigest() for data in raw_pair) != EXPECTED:
        raise ValueError("Input hash mismatch")
    axis = [i / 100 for i in range(10, 51)] + [i / 100 for i in range(75, 451)]
    curves = [load(data) for data in raw_pair]
    samples = []
    for _, x, volts, temp in curves:
        columns = [interpolate(x, series, axis) for series in (volts, temp)]
        for series, values in zip((volts, temp), columns):
            check = interpolate_sweep(x, series, axis)
            if max(abs(a - b) for a, b in zip(values, check)) > 1e-10:
                raise ValueError("Interpolation methods disagree")
        samples.append(columns)
    low, high = samples
    difference = [a - b for a, b in zip(low[0], high[0])]
    n = 41
    offset = statistics.median(difference[:n])
    base = difference[n:]
    adjusted = [error - offset for error in base]
    reduction = metrics(base)["mae_V"] - metrics(adjusted)["mae_V"]
    bands = []
    for lo, hi in ((75, 150), (150, 300), (300, 451)):
        start, stop = lo - 75, hi - 75
        bands.append(dict(charge_range_Ah=[lo / 100, (hi - 1) / 100],
                          baseline=metrics(base[start:stop]), adjusted=metrics(adjusted[start:stop]),
                          mean_temperature_C=[statistics.fmean(s[1][n+start:n+stop]) for s in samples]))
    return dict(initial_times_s=[c[0] for c in curves], charge_end_Ah=[c[1][-1] for c in curves],
                estimate_points=n, test_points=len(base), offset_V=offset, baseline=metrics(base),
                adjusted=metrics(adjusted), mae_reduction_V=reduction, prediction_pass=reduction >= 0.010,
                bands=bands)


def report(raw_pair):
    print(json.dumps(compare(raw_pair), sort_keys=True))
