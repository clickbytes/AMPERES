"""Extract pre-pulse-anchored samples on the frozen grid."""

import bisect
import csv
import io
import itertools
import math


TIMES = (1, 2, 5, 10, 20, 40, 60)


def parse(data):
    source = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    keys = ("Time (s)", "Current (mA)", "Voltage (V)", "Temperature (degC)")
    rows = [tuple(float(record[key]) for key in keys) for record in source]
    if not rows or any(not all(map(math.isfinite, row)) for row in rows):
        raise ValueError("Nonfinite or missing records")
    if any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("Non-increasing time")
    return rows


def candidates(rows):
    def label(row):
        return "rest" if abs(row[1]) <= 5 else "load" if row[1] <= -2000 else "other"

    previous = []
    for state, group in itertools.groupby(rows, key=label):
        segment = list(group)
        if state == "load":
            yield previous, segment
        previous = segment if state == "rest" else []


def interpolate(rows, start):
    times = [r[0] - start for r in rows]
    points = []
    gap_max = 0
    for time in TIMES:
        hi = bisect.bisect_left(times, time)
        if hi >= len(times):
            return None, gap_max, "short_coverage"
        if times[hi] == time:
            points.append((-rows[hi][1] / 1000, rows[hi][2]))
            continue
        lo = hi - 1
        gap = times[hi] - times[lo]
        gap_max = max(gap_max, gap)
        if gap > 2:
            return None, gap_max, "wide_interpolation"
        fraction = (time - times[lo]) / gap
        current, voltage = [rows[lo][k] + fraction * (rows[hi][k] - rows[lo][k]) for k in (1, 2)]
        points.append((-current / 1000, voltage))
    return points, gap_max, None


def extract(rows):
    samples, diagnostics = [], []
    for index, (rest, load) in enumerate(candidates(rows), 1):
        entry = {"pulse": index}
        diagnostics.append(entry)
        if not rest or rest[-1][0] - rest[0][0] < 300:
            entry["exclusion"] = "insufficient_pre_rest"
            continue
        start = load[0][0]
        anchor_gap = start - rest[-1][0]
        entry["anchor_gap_s"] = anchor_gap
        if anchor_gap > 2:
            entry["exclusion"] = "wide_anchor_gap"
            continue
        points, bracket, reason = interpolate(load, start)
        entry["max_bracket_s"] = bracket
        if reason:
            entry["exclusion"] = reason
            continue
        current_curve = [(TIMES[0], points[0][0])]
        current_curve.extend((r[0] - start, -r[1] / 1000)
                             for r in load if TIMES[0] < r[0] - start < TIMES[-1])
        current_curve.append((TIMES[-1], points[-1][0]))
        mean = math.fsum((b[0] - a[0]) * (b[1] + a[1]) / 2
                         for a, b in zip(current_curve, current_curve[1:])) / (TIMES[-1] - TIMES[0])
        minimum = min(i for _, i in current_curve)
        maximum = max(i for _, i in current_curve)
        entry["current_A"] = mean
        entry["current_spread_fraction"] = (maximum - minimum) / mean
        if maximum - minimum > 0.05 * mean:
            entry["exclusion"] = "unstable_current"
            continue
        samples.append((index, [(mean, time, rest[-1][2] - point[1])
                                for time, point in zip(TIMES, points)]))
        entry["exclusion"] = None
    return samples, diagnostics
