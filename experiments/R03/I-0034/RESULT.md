# I-0034 · Transfer of the D correction to E

The [protocol](PROTOCOL.md) was frozen at eaf0837. The run exited zero and emitted 376 assessment points. The indices, decoded member hashes, diagnostic summaries and separate model results are in [stdout](runs/primary.stdout). The two interpolation implementations agree within the frozen tolerance.

| E prediction | Bias mV | MAE mV | RMSE mV | Worst absolute mV |
|---|---:|---:|---:|---:|
| Uncorrected E C/10 curve | +108.182 | 108.182 | 108.426 | 129.975 |
| E C/10 with D's 85.957 mV correction | +22.225 | 22.225 | 23.385 | 44.018 |
| E C/10 with E's 87.272 mV correction | +20.910 | 20.910 | 22.138 | 42.703 |

The frozen correction reduced MAE by 85.957 mV and exceeded the 10 mV threshold. Refitting on E's early calibration interval reduced MAE by an additional 1.315 mV. E's own C/10 discharge is an input to all three forecasts. The transferred item is the fixed correction, not the voltage curve. Each corrected forecast still overpredicts across the grid. Mean temperatures on that grid were 25.769 °C for C/10 and 29.159 °C for C/2. This observation does not identify a causal thermal term.

The result covers one transfer within one data collection and uses constant-current programmes. It supplies no R03 acceptance evidence or cross-laboratory replication.
