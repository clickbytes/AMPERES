# I-0038 · Frozen relaxation transfer to cell E

The [protocol](PROTOCOL.md) was frozen in d6c3725 before accessing E's GITT export. The analytic predictor fixture passed. The run exited zero, with all 25 rests eligible and 1,475 assessment points. The largest interpolation bracket was 1.000000105 s. [Capture](runs/primary.stdout)

| Model | MAE mV | RMSE mV | Bias mV | Improved rests versus static |
|---|---:|---:|---:|---:|
| Static | 40.650 | 47.527 | −40.650 | — |
| Exponential frozen on D | 14.806 | 26.024 | −12.204 | 25/25 |
| Conditional on measured E temperature, coefficient frozen on D | 22.049 | 30.918 | −21.935 | 25/25 |

The exponential reduced overall MAE by 25.844 mV, above the 5 mV threshold. Unlike the descriptive result within D, the conditional temperature predictor did not have lower error than the exponential on E. This change in order is compatible with several explanations and does not identify a causal mechanism. Each prediction uses E voltage at 10 s as an anchor. No coefficients were fitted on E and no early voltage, full pulse trajectory, work or time-to-cutoff predictions were attempted. The two cells share one dataset and laboratory. This result is outside R03 acceptance.
