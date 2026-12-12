# I-0054 · Compare frozen NASA duration forecasts on the same cells

Based on ad6370a, I-0052 and I-0053. This is retrospective. The observed RW18–RW20 durations and the different outcomes of the earlier tests are known. Compare the three previously specified rules without fitting new parameters or selecting a subset by outcome.

Retrieve RW18, RW19 and RW20 via the I-0052 shared reader under its caps and validate each decoded member against its archived SHA-256. Select the same prior and first labelled power steps. Use baseline 1537.02 s, prior-capacity scaling with 2.131262983333334 Ah in the denominator, and the I-0053 voltage-map model at fixed 0.100 Ω. Verify archived observed durations and require the power criterion in each case. Use the same observed time boundary and an integration step of 0.001 Ah. Record any abstention. Do not rank an average over fewer cells as if it covered all three.

Report signed and absolute timing errors by cell and shared-set MAE if all three models produce forecasts everywhere. Also show pointwise gain versus both comparators. No prospective threshold or new claim of generalization follows from this analysis. No new cells, data source, parameter tuning or R03 change.

Run `python -B experiments/R03/I-0054/compare_frozen.py` from repository root with separate captured streams.
