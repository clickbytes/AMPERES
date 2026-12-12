# R02 · A retention constraint on a single first-order store

**A common rate for leakage and useful discharge cannot deliver more than one quarter of initial reversible work when the hold lasts at least as long as the discharge window.** This statement concerns the [specified model](PROTOCOL.md). It does not bound ordinary cells with different self-discharge and load mechanisms.

For equal rates let u be the fraction surviving one discharge-window duration in storage. At least one such duration passes before delivery. The most that remains is u, and at most 1 − u of that amount can be released in time. Their product peaks at ¼. Extra losses only decrease the result. This rejects the pilot's tied-rate H0 throughout its stated domain.

## How much rate separation would be necessary?

Allow a discharge rate g times the leakage rate and optimize the leakage rate separately for each proposed design. For a one-hour discharge, the [analytic solution](derivation.md) and [independent numerical search](numerical-method.md) yield the following nominal minimum ratios for 80% recovery of initial reversible work. The last three columns subtract a fraction of initial work once for auxiliary, switching and reset costs.

| Hold | Tied-rate maximum at no cost | Minimum g at 0% | Minimum g at 5% | Minimum g at 15% |
| --- | ---: | ---: | ---: | ---: |
| 1 h | 25.000% | 17.41 | 26.41 | 111.48 |
| 24 h | 1.502% | 417.88 | 633.90 | 2,675.60 |
| 7 days | 0.218% | 2,925.18 | 4,437.30 | 18,729.20 |
| 30 days | 0.051% | 12,536.49 | 19,017.01 | 80,267.99 |

![Minimum rate ratios at each cost and duration](rate-ratios.svg)

The ratio scales linearly with hold duration at fixed window and cost. It is dimensionless. A value of 418 means the effective productive rate would have to be about 418 times the effective leakage rate. It does not multiply capacity or energy. A control policy cannot establish that the required pair of rates is physically attainable.

## No robust pass at the nominal threshold

All 12 nominal designs are **unresolved** under the frozen guard band. The best point in each uncertainty rectangle includes the optimized nominal design at the lowest cost, exactly on the target up to numerical precision. Its worst point falls short. The worst fractions are approximately 78.77%, 78.79% and 78.89% at the three respective costs, across all holds. The interval combines ±10% installed-rate variation and up to one additional percentage point of initial work spent on auxiliaries. This is a deterministic stress case. It supplies neither a probability nor an error bar on any material.

This outcome follows in part from choosing the minimum nominal ratio with no design margin. It neither rules out more margin nor demonstrates robustness. Negative net entries for g = 1 with nonzero charges indicate an overhead larger than ideal output. Only c = 0 represents the passive comparator.

## Verification

- All 12 pairs passed [the comparison](compare.py). Largest relative discrepancies were below 5 × 10⁻¹³ for both g and the chosen leakage rate. The largest absolute discrepancy on the four reported fractions was below 5.3 × 10⁻¹⁴. These are agreements between implementations, not model uncertainty.
- [18 physical controls](control-design.md) include seven deliberately violating examples. All matched their signed predictions. Their predicates test separate conservation and limiting cases. They do not derive the effective switch from a microscopic reaction.
- The [run manifest](runs/manifest.json) records identical streams and successful exits on repeat. See [analytic rows](runs/first/analytic.stdout), [brackets](runs/first/analytic.stderr), [numerical rows](runs/first/numeric.stdout), [diagnostics](runs/first/numeric.stderr) and [control cases](runs/first/controls.stdout). The numerical diagnostics on stderr record convergence.
- Protocol 4d7353d preceded blind implementation. The three authors shared the frozen problem and model family. Code, notes and [hashes](inputs.json) were sealed in 4979bd9 before `python -B experiments/R02/I-0003/capture.py` from the repository root. Run that capture in a clean checkout of the sealed revision without a pre-existing runs folder. On the evidence checkout use `python -B experiments/R02/I-0003/compare.py` to check stored tables or `python -B experiments/R02/I-0003/plot.py` to regenerate the graphic.

The proof bounds an idealized integral, with no specified load curve, device volume, reverse reaction or selected material. For real storage, measured retention and delivered-power curves under compatible conditions are needed before the link between these effective rates can be tested.
