# I-0040 · Loaded pulse transfer from D to F

The [protocol](PROTOCOL.md) was frozen in fa7d395. The selected D hash matched I-0035 and the fitting result was emitted before retrieving F. Each cell provided 24 eligible pulses. The final pulse in each export lacked 60 s of continuous coverage. Both methods used the same pre-pulse voltage and conditional current input. The [capture](runs/primary.stdout) records ranges, fitted parameters, per-pulse metrics and exclusions. The run exited zero.

| Frozen D predictor assessed on F | MAE mV | RMSE mV | Bias mV |
|---|---:|---:|---:|
| Static resistance plus charge drift | 9.849 | 20.480 | +1.459 |
| Same features plus exponential mode | 9.288 | 20.225 | +1.459 |

The reduction was 0.562 mV, below the 5 mV prediction threshold. The dynamic variant improved 16 of 24 individual pulses. The predicted improvement failed. Fit selection returned the lower grid endpoint of 10 s. No physical relaxation timescale was established. The 80 s obtained from a separate model during rest is not substituted or inferred here.

Within the sampled 1–60 s load window and for these two specimens, the extra exponential mode added little predictive benefit over linear charge drift. This does not resolve other loads, temperatures, pulse durations or temperature conditioning. It is not a constant-power result and leaves R03 open.
