# I-0034 · LG M50T frozen correction on cell E

Based on 4c1ce00 and the I-0033 captured outcome. Method check outside R03 acceptance. The catalogue confirms that experiment 1 cell E has exactly one C/10 and one C/2 RPT0 discharge export. Select E before retrieving either file, because it is the first label after D in the same documented 25°C ageing group. Use exactly the two paths from I-0031, with no substitution on failure. The type of temperature recorded in the files remains separate from the ambient and ageing group labels.

Retrieve the same two verified ZIP index ranges and only the two E entries, using the I-0032 budget and local header, length and CRC checks. Hash decoded contents, confirm schema and process only strictly increasing time and discharge-positive integrated charge. Archive commands, versions, diagnostics and failures. Do not retain decoded bytes in the repository. No randomness.

Apply the I-0033 grid and comparator independently to the new specimen. The input curve is E at C/10. Compare its uncorrected prediction for E at C/2 with an otherwise identical prediction using the frozen D correction of 0.08595685836205558 V. Neither E assessment voltages nor E calibration voltages enter this correction. Test on the unchanged 0.75–4.50 Ah grid, with 0.01 Ah spacing. Stop and report infeasibility if either trace lacks coverage.

Primary prediction: the frozen D correction reduces MAE for E by at least 0.010 V. A smaller reduction, equality at zero improvement or a deterioration leaves this prediction unsupported. Report the exact reduction, bias, RMSE and worst absolute error. Require the two I-0033 interpolation methods to agree within 1e-10 in interpolated values. After recording the frozen result, use the prespecified 0.10–0.50 Ah calibration band of E to obtain an E-specific offset and evaluate it on the same later grid. Report this secondary result separately, with no pass criterion. Describe recorded temperatures and shared test provenance. No transfer claim beyond the two specific specimens and no constant-power extrapolation.

Run `python -B experiments/R03/I-0034/transfer.py` from the repository root with separate captured streams.
