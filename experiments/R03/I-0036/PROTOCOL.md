# I-0036 · Held-out comparison of resting voltage models

Based on a5de159 and I-0035. The I-0035 aggregate and per-pulse window shifts are visible. This is a fixed cross-validation diagnostic within one specimen, subject to future testing on an untouched export. It is outside R03 acceptance.

Retrieve the same single CSV under I-0035 bounds, verify decoded SHA-256 b458f129f74bdf92f6073e5360869036367f089e593fd0e23ecc8f27ef02d56d, and reproduce the rest classification. Index the 25 eligible rest segments in time order starting at one. Use the first 12 for estimation and the remaining 13 for assessment. Require all segments to cover the fixed time grid from 10 to 600 s at 10 s spacing, starting at the first recorded resting sample. Interpolate bracketed values, record maximum interpolation gap, and stop if a bracket exceeds 5 s. Report departure from the expected count or interval as infeasibility.

Compare voltage change relative to each segment's voltage at 10 s, and temperature change relative to its temperature at the same time. Voltage is in V, temperatures in °C and time in s. Use times 20–600 s inclusive for scoring.

1. Static comparison predicts zero change.
2. Exponential model predicts A times (1 − exp(−(t−10)/τ)). Fit one common amplitude A ≥ 0 by least squares for each τ in the fixed set {10, 20, 40, 80, 160, 320, 640, 1280} s. Select the least sum of squared training errors, breaking a tie toward smaller τ.
3. Temperature-only comparison predicts k times measured temperature change. Fit one common unconstrained k by least squares on training points. Stop on zero temperature variance. This is a conditional predictor with access to temperature during the rest. Any advantage does not attribute voltage evolution to temperature.

Predict the exponential will reduce overall assessment MAE by at least 0.005 V relative to the static comparison. Treat comparison with the temperature predictor as descriptive. Report MAE, RMSE, signed bias, and the number of segments with improved individual MAE. Compute metrics per segment and over the equally weighted grid. Disclose selection at the τ grid boundary, observed temperature ranges and elapsed-time gaps. Compare the selected amplitude against an independent direct least-squares normal-equation check. Require an analytic synthetic recovery check before loading measured data. Preserve any null or failed run. No prediction of discharge work, curve cutoffs or instantaneous resistance.

Run `python -B experiments/R03/I-0036/fit_rest.py` from the repository root. Archive both captured streams and the exit code.
