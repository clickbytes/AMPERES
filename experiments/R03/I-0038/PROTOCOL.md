# I-0038 · Test the frozen D relaxation model on cell E

Based on d9f6c40 and the I-0037 outcome. Outside R03 acceptance. Select the previously unread experiment 1 cell E RPT0 25-pulse 0.5C GITT discharge export from I-0031. E is the next alphabetical cell in the same documented ageing group and has the full programme listed. Earlier C/10 and C/2 exports for E were read. Its GITT export has not been read or used for fitting.

Retrieve only the exact member using the I-0037 direct catalogue selection, pinned directory and overlap checks, and existing range and decompression limits. Report the decoded content hash, provenance and any missing columns or invalid times. Use the same I-0035 chronological rest classifier and I-0036 anchoring and interpolation grid. Require 25 eligible rests and full 10–600 s coverage with no bracket above 5 s. Preserve any failure with no specimen substitution or change of range or threshold.

Predict from 20–600 s after the start of each observed rest, using voltage at 10 s as its anchor. Compare zero change with the frozen exponential parameters from D, A = 0.03259199685606811 V and τ = 80 s. A third, conditional prediction uses the observed E temperature changes and the frozen D coefficient −0.015374637964424377 V/°C. No coefficients are estimated on E. The temperature predictor uses observations after the voltage anchor and therefore has different inputs. Report overall and individual rest MAE, RMSE and signed bias, and count improved rests. Predict at least a 0.005 V overall MAE reduction for the exponential versus static. Make no directional prediction comparing the conditional predictor with the exponential.

Verify the fixed predictors on an analytic synthetic recovery case before retrieval. Use the standard library, no seed. Preserve command, versions, outcomes and hashes. The comparison is cross-cell under shared dataset and instrumentation, with no lab independence or causal separation of thermal and relaxation effects.

Run `python -B experiments/R03/I-0038/transfer_rest.py` from the repository root with separate captured streams.
