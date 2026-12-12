# Draft contract for measured reference traces

This design supports [T-0004](../tasks/T-0004.md) and the [reference model](REFERENCE_MODEL_DRAFT.md). Freeze concrete data, split sizes, uncertainty and tolerances in the validation protocol before fitting. [I-0011](../experiments/R03/I-0011/RESULT.md) provides numerical fixtures. Its solver tolerances do not set empirical accuracy.

## Trace package

Preserve original bytes under the applicable reuse terms. Put the normalized trace, provenance and split in separate versioned files. Record SHA-256 for each original artifact, normalized output and converter revision. Keep the following per-trace manifest fields.

| Group | Fields |
|---|---|
| Source | Publisher, source URL or DOI, revision, archive member, acquisition date, rights and byte hash |
| Specimen | Model, variant, lot, specimen, cycle, health, capacity basis, conditioning and geometry |
| Service | Measurement boundary, load profile and setpoint, ambient and cell temperature, onset and cutoff definitions, observed event bracket |
| Instruments | Channel units, calibration revision and uncertainty, shared uncertainty groups, time origin and alignment |
| Limits | Incomplete fields with reasons, exclusions, censored events and gap declarations |

Use long-form observations `trace_id,seq,t_s,channel,value,unit,quality,missing_reason,raw_locator`. Retain acquisition order, original sample indices and channel clocks. Use elapsed seconds, signed discharge-positive current and explicit ports. Keep measured power, derived voltage times current and setpoints as distinct channels. Record raw units, scale, offset, sign and synchronization rule. Reject duplicate sample keys, inadmissible nonfinite values and time reversal within a channel. Preserve gaps and justify any alignment or interpolation with the frozen policy.

## Calibration and held-out verification

Group all records from one specimen, including multiple cycles, fragments, derived curves and mirrors. For claims about unseen lots, hold out whole lots. Document groups before modeling and freeze a deterministic assignment with a preregistered group count for each control, boundary and profile. If using a seeded split, freeze the seed and sort UTF-8 SHA-256 digests of the seed and canonical group identifiers. Keep any shared calibration uncertainty across the split explicit. Insufficient independent groups blocks a generalization claim.

Fit on calibration groups. Seal predicted outputs before releasing held-out scoring. Measure or source independent U, R, Q and device-loss calibration when the model requires them. Define metrics and tolerances from sensor, time-base and protocol uncertainty before scoring. Preserve common uncertainties in paired comparisons.

## Review

Require an anchor, a high-energy control and an alternative control under a common service boundary, with observed load compliance. Review curve residuals, cutoff event and timing, delivered work and the applicable port ledger. At fixed power, duration and delivered work share evidence. Power-only data support energy integration when otherwise eligible and leave voltage and current residuals unresolved.

Report incompatible or unknown channels separately. Missing onset or censored stop requires a stated bound or an unresolved result. Disclose all failed cases. A second reviewer reconstructs the score from sealed inputs and frozen rules. [R03](../ROADMAP.md) remains open until the matched empirical criteria and independent review are complete.
