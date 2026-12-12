# I-0055 · Transfer frozen NASA forecasts to later reference cycles

Based on d057db4 and the I-0054 results. The first power-discharge outcomes of RW18–RW20 are known. Their sixth labelled reference power discharges have not been analyzed. Select the sixth exact occurrence for each of the same three specimens before opening its numerical vectors. Pair it with the closest preceding exact reference discharge. Require both types D and require that the preceding constant-current reference occur after the fifth power step, to avoid carrying an older reference across an unobserved cycle block. No replacements.

Retrieve only the same three verified NASA members under I-0054 transfer constraints and match their decoded hashes. Keep the unscaled RW17 time of 1537.02 s, its initial reference charge of 2.131262983333334 Ah and the voltage-map resistance 0.100 Ω. Do not fit on these specimens. Use three forecasts for the sixth power step:

1. The first observed 15 W duration of that same specimen, which is already available by the forecast date. Use the fixed values 1441.57, 1517.42 and 1496.70 s for RW18, RW19 and RW20.
2. The same specimen's first duration multiplied by the sixth paired reference charge divided by its first paired reference charge. Freeze the first paired charges from I-0054 at the observed precision before execution.
3. I-0053's voltage-map method with the sixth paired reference curve and fixed 0.100 Ω, at charge step 0.001 Ah. No extrapolation beyond the reference support.

Also report the unscaled RW17 duration as a historical comparator without a threshold. Emit all predictions before inspecting the sixth measured power-step voltage, current or time samples. As before MAT deserialization loads all steps together. Require the exact 15 W programme label, median power within 0.75 W, positive voltage, no current sign reversal and strictly increasing time. Report recorded temperature separately and flag values below absolute zero as unusable. Report selected indices, maximum time gaps, errors and MAE over the full common set. If any reference pairing, transport or model availability fails, keep individual outcomes and abstain from a complete-set conclusion.

Predict the voltage map reduces common-set MAE by at least 5 s versus both same-specimen rules. Ties or smaller improvements fail this prediction. Treat this as held-out later-cycle analysis within the known archive and same instruments. No new temperature inference and no R03 qualification.

Run `python -B experiments/R03/I-0055/later_cycles.py` from repository root with separate captured streams.
