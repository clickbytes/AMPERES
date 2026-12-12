# I-0056 · Sequential recalibration worsened the seventh-cycle forecasts

The [protocol](PROTOCOL.md) was frozen in 1e14954. All three member checks, reference pairings, duration-integration checks and target median-power checks passed. The run exited zero. Predictions were recorded before analysis of the seventh-step measurements. [Capture](runs/primary.stdout)

| Forecast | Common-set MAE s |
|---|---:|
| Voltage map calibrated on sixth cycle | 260.222 |
| Voltage map with fixed 0.100 Ω | 187.616 |
| Direct sixth-duration persistence | 110.153 |
| Sixth duration scaled by reference charge | 74.006 |

The calibrated map worsened MAE by 72.606 s versus fixed resistance and by 150.068 s versus persistence. The 5 s improvement prediction failed. Its fitted parameters of 0.125, 0.133 and 0.128 Ω are interior grid points. The resulting forecasts underestimate the seventh durations by 241–278 s, whereas the fixed-R forecasts overestimate them by 139–222 s. Improving the fit at low passed charge on the preceding cycle therefore did not improve cutoff forecasts in this comparison.

The best rule for this same-cycle transition was charge-scaled persistence, which still overestimated duration by 51–89 s. This result is limited to these cycles and three same-laboratory specimens. It supplies no temperature causality, physical resistance identification, or validation of R03.
