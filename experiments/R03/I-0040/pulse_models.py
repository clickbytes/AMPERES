"""Fit two nested, nonnegative models of sampled voltage drops."""

import itertools
import math


TAUS = (10, 20, 40, 80, 160, 320, 640, 1280)


def dot(left, right):
    return math.fsum(a * b for a, b in zip(left, right))


def solve(matrix, target):
    rows = [list(row) + [rhs] for row, rhs in zip(matrix, target)]
    n = len(rows)
    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(rows[i][k]))
        rows[k], rows[pivot] = rows[pivot], rows[k]
        diagonal = rows[k][k]
        if abs(diagonal) < 1e-14:
            raise ValueError("Singular active-set system")
        rows[k] = [v / diagonal for v in rows[k]]
        for i in range(n):
            if i != k:
                multiplier = rows[i][k]
                rows[i] = [a - multiplier * b for a, b in zip(rows[i], rows[k])]
    return [row[-1] for row in rows]


def features(current, time, tau):
    base = (current, current * time)
    return base if tau is None else base + (current * -math.expm1(-time / tau),)


def fit_at_tau(samples, tau):
    matrix = [features(i, t, tau) for i, t, _ in samples]
    target = [drop for _, _, drop in samples]
    columns = list(zip(*matrix))
    count = len(columns)
    best = (dot(target, target), (0,) * count)
    for size in range(1, count + 1):
        for subset in itertools.combinations(range(count), size):
            active = [columns[k] for k in subset]
            gram = [[dot(a, b) for b in active] for a in active]
            rhs = [dot(column, target) for column in active]
            try:
                answer = solve(gram, rhs)
            except ValueError:
                continue
            if min(answer) < 0:
                continue
            coefficients = [0] * count
            for idx, value in zip(subset, answer):
                coefficients[idx] = value
            residuals = [dot(row, coefficients) - y for row, y in zip(matrix, target)]
            best = min(best, (dot(residuals, residuals), tuple(coefficients)))
    loss, coefficients = best
    # Independent first-order check of the optimum on the nonnegative cone.
    residuals = [dot(row, coefficients) - y for row, y in zip(matrix, target)]
    gradients = [dot(c, residuals) for c in columns]
    if any(g < -1e-7 or (weight > 0 and abs(g) > 1e-7)
           for g, weight in zip(gradients, coefficients)):
        raise ValueError("Nonnegative fit failed optimality balance")
    return loss, coefficients


def fit(samples):
    _, static = fit_at_tau(samples, None)
    _, tau, dynamic = min((loss, tau, coefficients)
                          for tau in TAUS for loss, coefficients in [fit_at_tau(samples, tau)])
    return static, dynamic, tau


def score(samples, coefficients, tau):
    # Voltage prediction minus measured voltage is the negative drop error.
    errors = [y - dot(features(i, t, tau), coefficients) for i, t, y in samples]
    n = len(errors)
    return dict(mae_V=math.fsum(map(abs, errors)) / n,
                rmse_V=math.sqrt(dot(errors, errors) / n), bias_V=math.fsum(errors) / n)


def synthetic_check():
    known = (.02, .00007, .04)
    times = (1, 2, 5, 10, 20, 40, 60)
    samples = [(i, t, dot(features(i, t, 80), known)) for i in (1, 2.5) for t in times]
    _, coefficients, tau = fit(samples)
    if tau != 80 or max(abs(a - b) for a, b in zip(known, coefficients)) >= 1e-9:
        raise ValueError("Synthetic parameters were not recovered")
