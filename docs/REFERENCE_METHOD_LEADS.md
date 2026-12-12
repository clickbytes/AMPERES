# Open datasets for testing validation methods

**Practical takeaway.** A battery can recover voltage during a break. Modeling that recovery helped during rest. For predicting when a device would shut down, a simple estimate based on the previous cycle sometimes worked better.

## LG M50T · Two discharge currents and relaxation

Metadata review on 2026-12-12 UTC. [Kirkaldy et al., Zenodo 7235858, v1](https://zenodo.org/records/7235858) identify LG GBM50T2170 cells and a Biologic BCS-815 cycler. The long reference test describes C/10 and C/2 discharges between 4.2 V and 2.5 V plus 0.5C GITT pulses with one-hour rests. Both long and short tests report 25°C. Base cooling requires distinguishing fixture, ambient and cell surface temperatures. [Authors' paper](https://doi.org/10.1021/acsaem.2c02047)

For a separate lumped model test, fit one current and predict voltage at the other. Use post-pulse traces to distinguish immediate drop from slower relaxation. Split fitting and validation before reading outcomes. Check raw timestamps, voltage, current, trial labels and thermal conditions on the same cell. Reserve an entire additional cell for transfer testing.

The 21700 format and constant-current program exclude these data from the matched R03 comparison.

### Files and negative control

The [Zenodo record](https://zenodo.org/records/7235858) describes step-specific CSV exports with time, voltage, current, charge and temperature. It lists CC BY 4.0 and one 850.4 MB archive, `Battery Degradation Data.zip`, with declared MD5 `1f8f32edc26bdb8ed79163ace038170e`. The initial metadata review left checksum, file contents, units and continuity between steps unverified.

The authors retained a faulty RPT4 record for cell A in experiment 5 and identified a bad electrical connection. Flag it before splitting. Keep it separate to test fault detection and use independent measurements to score predictions. Map files to tests and freeze a healthy cell, trace split, missing-data rule and error metric before loading the export. No fitting at this step.

The [ZIP directory check](../experiments/R03/I-0030/RESULT.md) found RPT0 and RPT4 paths for the same cell. The next protocol needed second-current and pulse paths and byte ranges for a healthy cell with complete tests. Exclude faulty RPT4 from fitting and healthy-data scoring.

### Initial result and transfer test

The directory contained complete filename sets for 17 cells. Two constant-current traces were verified for experiment 1 cell D. A constant correction fitted early in C/2 reduced later mean absolute error (MAE) from 105.8 to 19.8 mV. Corrected predictions still exceeded voltage throughout the scoring range. [Filename matching](../experiments/R03/I-0031/RESULT.md) · [CSV check](../experiments/R03/I-0032/RESULT.md) · [Forecast comparison](../experiments/R03/I-0033/RESULT.md)

Transfer plan. Choose E or F from the same temperature group and freeze criteria before reading voltages. Compare its uncorrected C/10 curve with the same curve using D's correction. Only then refit on the second cell's early C/2 segment to test repeatability separately. Record shared delivered-charge range, temperature and limitations of the common test rig.

On E the transferred correction gave 22.2 mV MAE versus 108.2 mV uncorrected and 20.9 mV refitted. All used E's C/10 curve. Two steady currents leave the relative contributions of instantaneous voltage drop and slower relaxation unresolved. GITT pulses can test them separately. [Transfer result](../experiments/R03/I-0034/RESULT.md)

### Post-pulse rest

On D the median voltage rise between early and late windows was 44.8 mV while recorded temperature fell. A hash check stopped the first comparison after selection of the wrong ZIP entry. After correcting the read, an exponential time model reduced mean error across 13 later rests from 50.6 to 22.4 mV. A conditional model using temperature measured during rest achieved 20.4 mV. All models underestimated the rise on average. [Post-pulse measurement](../experiments/R03/I-0035/RESULT.md) · [Archived failure](../experiments/R03/I-0036/RESULT.md) · [Model comparison](../experiments/R03/I-0037/RESULT.md)

Compare a lumped relaxation state with a separate thermal state. One curve leaves the mechanism and need for 3D unresolved. Use an unread export with comparable windows and thermal conditions. Distinguish predictions that rely on temperature during the test from those made without it. [Comparison protocol](../experiments/R03/I-0036/PROTOCOL.md)

On E's previously unread GITT trace, D's frozen exponential model reduced mean error from 40.7 to 14.8 mV and beat the constant model on all 25 rests. The recorded-temperature model achieved 22.0 mV. E supplied a voltage anchor at second 10 of each rest. For prediction under load, initialize from information available before the profile begins and use different temperatures or pulse lengths to separate parameters. The 80 s value remains specific to D's fit. [Cell E test](../experiments/R03/I-0038/RESULT.md)

## Nebl et al. · Constant-power traces

Review on 2026-12-12 UTC. The [primary data record](https://data.mendeley.com/datasets/ptxpzt876r/1), version 1 dated 2020-05-28, DOI 10.17632/ptxpzt876r.1, describes constant-power discharge and lists CC BY NC 3.0. The initial view showed the description without a file list. A [secondary review, references 120–121](https://www.research.ed.ac.uk/files/206117798/Batteries_Li_ion_battery_data_and_where_to_find_it_final_draft_.pdf) mentions cylindrical 18650 cells and nominal 25°C ambient. No REF model or 2.16 W trace was confirmed.

Check whether the files contain cell-level time, voltage and current or only power and cutoff-time summaries. Verify models, power range, temperature, cutoff and measurement boundary. Respect the record's noncommercial condition when selecting uses. Even unmatched measurements could test constant-power methods outside R03.

The [public v1 file list](https://data.mendeley.com/public-api/datasets/ptxpzt876r/files?folder_id=root&version=1) confirmed two archives. `Figures.zip` has 24,872,388 bytes. `Measurement Data.zip` has 10,418,366 bytes, ID `8f031ea1-69f8-499c-b219-36d9ac9f0606` and declared SHA-256 `8922a6f25ccd6d422e2c476dc5aaf3b8b4e98bee6cbb482d2432b1c00e812fa4`. Only metadata was verified. Contents, measurements and the full download hash remain unchecked.

[Download attempt I-0044](../experiments/R03/I-0044/RESULT.md) returned HTTP 403 before content access.

## NASA RW17–RW20 · Separate constant-power lead

The [NASA portal](https://data.nasa.gov/dataset/randomized-battery-usage-5-high-temperature-right-skewed-random-walk) identifies RW17–RW20, random aging currents of 0.5–5 A and reference cycles. An [Ames/KBR slide, page 6](https://www.nasa.gov/wp-content/uploads/2024/01/predicting-maximum-temperatures-of-a-li-ionbattery-on-a-simulated-flight-profile-using-amodel-based-prognostics.pdf#page=6) names LG ICR18650S3 and shows an example 15 W discharge in the Randomized Battery Usage series. The slide alone leaves the specific cell unknown. Initial reading covered the portal and slide only.

The public [ZIP resource page](https://data.nasa.gov/dataset/randomized-battery-usage-5-high-temperature-right-skewed-random-walk/resource/01a1842e-8833-41a1-bd3a-468b22bc5d6b) lacks a preview and has a license label requiring clarification. The portal links to US government work information. Direct browser access initially yielded no file. Before accepting a method control, verify instructions, reuse conditions, cycle labels and measured voltage times current. The R03 service requires 2.16 W.

A metadata check of the public [download URL](https://data.nasa.gov/docs/legacy/ames/5.RW_Skewed_High_Room_Temp_DataSet_2Post.zip) confirmed a NASA file server redirect and HTTP 206 for the last byte. Headers reported 89,847,431 bytes and ETag `9a0fabc687ae3a8d990c9d6f2f0412d4`. This check read headers only. Temporary redirect credentials were omitted. The ETag compares response versions independently of later fragment hashes.

The directory and instructions identified separate MAT and R entries for RW17–RW20 and the reference measurement label. [ZIP directory](../experiments/R03/I-0046/RESULT.md) · [Archive instructions](../experiments/R03/I-0047/RESULT.md)

The first labeled RW17 trace contains 770 samples spanning 14.9938–15.0042 W. Two integration methods gave about 6.404 Wh over the observed interval. Recorded temperature rose within 25.46–49.99°C. Model comparison needs separate calibration, an initialization rule and temperature assessment. Use as a 15 W control once reuse conditions are clear. R03 still needs other measurements. [First trace audit](../experiments/R03/I-0049/RESULT.md)

RW18 confirmed the power program on a second cell and delivered 6.006 Wh over the observed interval to 3.2 V. Its temperature channel stays below absolute zero. Keep electrical and thermal quality decisions separate. Leave temperature unknown instead of assuming ambient or copying RW17. [Second trace audit](../experiments/R03/I-0050/RESULT.md)

### Predicting time to cutoff at 15 W

Scaling RW17 by charge alone from a roughly 1 A test increased held-out RW19 error by 0.54 s. A full voltage curve with effective resistance reduced error on separate held-out RW20 from 40.32 to 21.14 s. The resistance fit hit the grid boundary, leaving physical resistance unidentified. Retrospective MAE on the same RW18–RW20 cases was 51.79 s uncorrected, 48.94 s charge-scaled and 34.49 s with the voltage curve. [RW19](../experiments/R03/I-0052/RESULT.md) · [RW20](../experiments/R03/I-0053/RESULT.md) · [Common comparison](../experiments/R03/I-0054/RESULT.md)

On cycle six the frozen voltage model improved MAE over charge scaling by 16.82 s but overpredicted duration by 126–161 s and did worse on RW18. Separate earlier calibration from later evaluation. Attributing the error to temperature or resistance requires additional observations. All 15 W trials remain outside R03. [Later cycles](../experiments/R03/I-0055/RESULT.md)

For cycle seven, recalibrating early in cycle six worsened MAE to 260.2 s. Fixed resistance gave 187.6 s, repeating the previous duration gave 110.2 s and scaling that duration by charge gave 74.0 s. Keep both simple sequential predictions for the same cell and service. For cross-cell tests retain the voltage model and a simple prediction from another cell. Fitting the opening segment alone cannot establish cutoff time. [Sequential calibration test](../experiments/R03/I-0056/RESULT.md)
