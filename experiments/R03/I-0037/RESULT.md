# I-0037 · Held-out rest model comparison

The explicit-entry retry was frozen in d9f6c40. It verified the selected GITT filename, checked its decoded hash against I-0035 and exited zero. All 25 rests covered the fixed time grid. Maximum interpolation bracket was 1.000000105 s. The synthetic fit and independent amplitude check passed. [Capture](runs/primary.stdout)

| Model | Assessment MAE mV | RMSE mV | Bias mV | Improved rests versus static |
|---|---:|---:|---:|---:|
| Static | 50.624 | 58.821 | −50.624 | — |
| Exponential | 22.389 | 35.858 | −22.178 | 13/13 |
| Conditional on measured temperature | 20.447 | 34.397 | −18.162 | 13/13 |

The exponential reduced MAE by 28.235 mV, above the 5 mV prediction threshold. The selected effective time parameter was 80 s, inside the grid, with 32.592 mV amplitude. These parameters summarize this model and training split. The temperature predictor had access to the measured temperature during each assessment rest and is conditional. Its slightly lower error supplies no causal identification. All models still have negative mean errors. The test uses 767 assessment points from later rests in one known experiment. It does not show generalization to an untouched record or standard constant-power load. R03 remains open.
