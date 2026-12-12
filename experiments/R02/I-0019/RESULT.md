# R02 · I-0019 · Endpoint power and module sharing

The [frozen protocol](PROTOCOL.md) passed all seven fixtures. The pre-existing longer-hold gross prediction remains failed. The new endpoint bound gives 4(exp(−1/2)−1/2)−1/2≈−0.0738774, excluding every allowed composition of the extended I-0017 library at the longer hold.

| Low-ceiling fraction | Endpoint power margin at q=0.41 | Full duty |
|---:|---:|---|
| 0 | −0.010000 | No |
| 0.25 | +0.059272 | Yes |
| 0.50 | +0.128545 | Yes |
| 0.75 | +0.140768 | Yes |
| 1 | −0.021440 | No |

With fixed total stock at each time, the low-ceiling-first allocation minimizes the amount left in the low-ceiling module. It therefore maximizes total instantaneous capability in the specified two-module model. Nonnegative terminal stocks and power margin imply nonnegative stocks and adequate power along the entire greedy path. Negative stocks in failed evaluations are hypothetical continuations. They are not operating trajectories.

The pure-low equality fixture completes, and the insufficient-stock case fails. Independent review confirmed maximum paired discrepancy 9.415e−10 across dimensionless continuous quantities, and maximum primary closure residual 2.777e−17. The numerical method reconstructs high stock by conservation. The reported grid does not establish an optimal volume fraction or physical realizability. R03 remains blocked at 3/12. [Capture manifest](runs/manifest.json).
