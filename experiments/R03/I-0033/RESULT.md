# I-0033 · Within-cell current transfer

The [frozen protocol](PROTOCOL.md) was committed at 4c1ce00. Both decoded CSV SHA-256 values matched I-0032. The two interpolation methods agreed within the frozen tolerance at all grid points. The run exited zero. [Captured diagnostics](runs/primary.stdout)

The estimated constant shift was 85.957 mV from 41 calibration points. Across the 376 assessment points, 0.75–4.50 Ah, it improved MAE by 85.957 mV, exceeding the prespecified 10 mV threshold.

| Model | Bias mV | MAE mV | RMSE mV | Max absolute mV |
|---|---:|---:|---:|---:|
| C/10 curve directly | +105.800 | 105.800 | 106.048 | 130.634 |
| C/10 curve with constant shift | +19.843 | 19.843 | 21.124 | 44.677 |

The correction still overpredicts voltage at every assessment point, as shown by positive bias equal to MAE across the full grid. Mean residual grows from 16.752 mV in the first charge band to 23.192 mV in the last. Recorded mean temperatures for C/2 are higher in every band. Their difference is descriptive and does not identify a causal thermal contribution. Equal starting state is unverified. The run used two measured traces for one cell and a held-out segment, with no transfer evidence across specimens or to constant-power operation. R03 acceptance is unaffected.
