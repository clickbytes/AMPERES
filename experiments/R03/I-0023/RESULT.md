# R03 · I-0023 · Work bounds with sampled power and ambiguous stop

The [frozen controls](PROTOCOL.md) passed. Two independent exact rational methods agreed on all bounds and classifications. The independent reviewer also verified the widths and both null reasons.

| Case | Work interval in J |
|---|---:|
| Sparse exact samples | [41.2, 45.2] |
| Noisy samples | [41.0, 45.4] |
| Uncertain stop | [41.2, 49.56] |
| Continuous rectangle | [38469.816, 39290.616] |

Two samples at 2.16 W gave 43.2 J by trapezoidal integration. The declared slope bound still allowed an exact work interval straddling 43.2 J. In the inconsistent case the required between-sample change was larger than allowed. The unsupported continuous guarantee case abstained. The bounds assume known onset and a nonnegative Lipschitz pre-stop extension where specified. A sample at the earliest stop is read at the pre-stop limit. Unknown onset was not exercised as a separate fixture.

This tests interval calculation. The limits are synthetic and do not establish measured accuracy or a between-sample guarantee for HYDRA. See [sealed run manifest](runs/manifest.json). Stage progress is 3/12.
