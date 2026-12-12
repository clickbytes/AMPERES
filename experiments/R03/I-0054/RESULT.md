# I-0054 · Retrospective common-specimen comparison

The [protocol](PROTOCOL.md) was frozen in d057db4. All three MAT hashes agreed with their individual captures, the first labelled step was verified at nominal 15 W in every case, and the run exited zero. No parameters were changed. [Capture](runs/primary.stdout)

| Cell | Absolute error using unscaled RW17, s | Charge ratio, s | Voltage curve and frozen R, s |
|---|---:|---:|---:|
| RW18 | 95.450 | 87.849 | 66.684 |
| RW19 | 19.600 | 20.144 | 15.656 |
| RW20 | 40.320 | 38.841 | 21.137 |
| Common-set MAE | 51.790 | 48.945 | 34.492 |

The voltage-map rule improved each cell versus both other rules, but all nine forecasts remain too long. RW19's MAP improvement versus the unscaled baseline is only 3.944 s. The three first measured power durations were known before this common-set comparison. The table therefore supports a descriptive model comparison under shared source and conditions. It adds no prospective evidence, parameter identification, or validation at the R03 2.16 W service.
