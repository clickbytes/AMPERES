# I-0055 · Later-cycle NASA forecast transfer

The [protocol](PROTOCOL.md) was frozen at 0ba705c. All three member hashes and sixth-step pairings matched their requirements. All three measured steps met the nominal 15 W criterion. Every forecast was printed before inspecting the target step's numerical values. The run exited zero. [Capture](runs/primary.stdout)

| Cell | Observed s | First duration absolute error s | Charge-ratio error s | Voltage-map error s |
|---|---:|---:|---:|---:|
| RW18 | 1150.29 | 291.280 | 106.535 | 126.224 |
| RW19 | 1094.28 | 423.140 | 206.357 | 161.078 |
| RW20 | 1139.15 | 357.550 | 176.111 | 151.227 |
| Mean absolute error | | 357.323 | 163.001 | 146.176 |

The voltage map exceeded the prespecified 5 s average improvement against both rules, by 211.147 and 16.824 s respectively. It was worse than charge scaling on RW18. It overpredicted all three durations by 126–161 s. The historical RW17 comparator had MAE 409.113 s.

The measured sixth RW18 step has numerically plausible recorded temperatures. This does not resolve or replace the invalid values in its first step. These observations identify neither thermal causality nor a physical change in resistance. All cells share one dataset and instrumentation. R03 at 2.16 W is unaffected.
