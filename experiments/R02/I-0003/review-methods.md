# R02 · Independent review of the two optimization methods

2026-12-12 UTC · Signed by the controls author. I first read the two methods and their results after capture. I reviewed the [protocol](PROTOCOL.md), implementations, proofs, diagnostics and raw tables without importing or rerunning the solvers. My own controls require separate manual review.

**Recommendation.** Accept the optimization and uncertainty results for this first-order class. H0 fails for every admitted hold ratio, H1 holds under the stated assumptions, and the recorded comparisons give no H2 failure. No result here demonstrates a physical rate switch.

## Independent check of the bound

Use hold exposure y = kh and relative exposure q = gd/h, both dimensionless. At positive y the log of the gross fraction has derivative −1 + q/(exp(qy) − 1) with respect to y. It decreases from positive infinity to −1, giving a unique peak at y = ln(1 + q)/q. The gross fraction vanishes at both boundaries. This reproduces the [analytic result](derivation.md) including the conversion back to inverse seconds. For a tied rate and h ≥ d, q ≤ 1, so at every y the gross fraction is at most exp(−y)(1 − exp(−y)) ≤ 1/4. Equality is possible at h = d and y = ln 2. Only zero-cost tied rows represent the passive comparator.

The derivative of the log of the optimized gross fraction with respect to q is ln(1 + q)/q² > 0. Its gross fraction tends to one as q increases without bound. Each required gross target from 0.80 through 0.95 therefore selects a unique q above one. Raising cost increases q. At fixed cost the minimum gain equals q times h/d while the optimal leakage rate scales as 1/h. In both tables the largest relative departure of either scaling from its h/d = 1 row is below 3e-13. This is a consistency check on the frozen grid.

## Solvers and capture

[Analytic bisection](analytic.py) maintains opposite residual signs allowing equality on the right. [Direct search](numeric.py) uses the original objective and golden-section comparisons. Its [shape argument](numerical-method.md) applies to the positive gross fraction even when the net fraction is negative. A fresh midpoint above both widened endpoints brackets the single peak. Multiplying retention at the left endpoint by release at the right bounds every gross value inside. The gain search declines to choose a side when that enclosure straddles the target. Neither binary floating-point signs nor a decimal padding allowance constitute a formal directed-rounding certificate.

I checked all nine [input hashes](inputs.json) and the seal against Git revision 4979bd9 and the [manifest](runs/manifest.json), recomputed the stream hashes and compared first and repeat bytes. All six process exits were zero. Both tables contain all 12 ordered cases with finite values, positive rates, gains above one and matching verdicts. I inspected the [analytic diagnostics](runs/first/analytic.stderr) and [numerical diagnostics](runs/first/numeric.stderr) for each row, including bracket signs, widths, enclosed peaks and installed intervals. Maximum relative gain bracket widths were below 1e-13 and 8.4e-13 respectively. At most 44 analytic bisections, 40 numerical gain iterations and 79 recorded selected or tied peak iterations were needed.

I independently recomputed maxima from the [analytic](runs/first/analytic.stdout) and [numerical](runs/first/numeric.stdout) tables. Entries below are rounded up. Relative denominators use analytic values.

| Comparison | Maximum error bounded by | Frozen limit |
| --- | ---: | ---: |
| Absolute passive | 2.78e-17 | 1e-9 |
| Absolute net and high | 5.23e-14 | 1e-9 |
| Absolute low | 5.27e-14 | 1e-9 |
| Absolute net to target across both tables | 6.02e-14 | 1e-9 |
| Relative gain | 4.90e-13 | 1e-7 |
| Relative leakage rate | 3.62e-13 | 1e-5 |

## Why all 12 verdicts are unresolved

At the exact minimum gain the peak is 0.80 by construction. The installed range contains it and the smallest cost is nominal, so the upper extreme is 0.80. Even at that same rate, increasing cost by 0.01 gives 0.79. The lower extreme can only be smaller or equal. Both methods check both rate endpoints at high cost and include the interior peak at nominal cost, holding gain fixed. All reported bounds agree with this argument within tolerance. The guard band therefore yields unresolved despite successful convergence. These nominal designs cannot guarantee 0.80 throughout the rectangle. Larger gains were outside this robustness check.

This conclusion assumes one homogeneous inventory, constant effective rates, perfect useful collection, no competing discharge losses and additive overhead independent of gain. Independent mechanisms, time-dependent control and real device costs require separate models. No charging efficiency, power trajectory or material ranking follows.
