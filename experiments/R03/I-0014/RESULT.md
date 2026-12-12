# R03 · I-0014 · Cost-aware observation choice

The [frozen protocol](PROTOCOL.md) passed. Two independently sealed methods agreed on all 18 scenarios and all 270 candidate measurements. There were 24 infeasible actions, 194 feasible actions without guaranteed classification and 52 with guaranteed classification. Both scripts exited zero. The [capture manifest](runs/manifest.json) records exact scenario agreement.

| Voltage error bound | SOC error bound | Cost scale | Chosen SOC | Chosen current | Score | Gain over optional fixed |
|---:|---:|---:|---:|---:|---:|---:|
| 0.005 V | 0 | 1 | 0.25 | 0.90 A | 0.815 | 0.085 |
| 0.005 V | 0.025 | 1 | 0.25 | 1.20 A | 0.755 | 0.025 |
| 0.030 V | 0 | 1 | 0.25 | 1.50 A | 0.695 | 0.695 |
| 0.030 V | 0.025 | 1 | 0.50 | 1.80 A | 0.610 | 0.610 |

The policy abstained in the other 14 scenarios and equaled the optional fixed policy there. This covered all nine high-cost combinations, all cases with voltage error 0.080 V and all cases with SOC error 0.10. The optional fixed policy chose to measure twice. The optimizer improved on forced fixed measurement in all 18 scenarios.

A third reviewer checked the seals, counts and comparisons. All winners were unique and the fixed baseline was feasible everywhere, leaving tied winners and an infeasible fixed baseline untested by the scenario grid. The cost scale is synthetic. The guarantee applies to two fixed hypotheses and the declared bounded errors. The test neither estimates detection probabilities nor qualifies an R03 reference.
