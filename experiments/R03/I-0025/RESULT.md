# R03 · I-0025 · Exact baseline for two observations

The [frozen protocol](PROTOCOL.md) passed. Two implementations agreed on 15 single-action decisions, 45 ordered-pair projections and the optimal values. An independent review reproduced the projections using integer-millivolt difference constraints and compared conditional choices on open cells and endpoints.

| Bias model | Error bound | Best static cost with at most two readings | Adaptive worst-case cost |
|---|---:|---:|---:|
| Wide shared | 0.005 V | 0.15 | 0.15 |
| Wide shared | 0.010 V | 0.18 | 0.18 |
| Wide shared | 0.015 V | Abstain | Abstain |
| Wide independent | 0.005 V | Abstain | Abstain |
| Narrow shared | 0.005 V | 0.09 | 0.09 |

With shared bias and 0.010 V error, some observations permit the cheaper 0.90 A follow-up. A worst-case history still requires the 1.20 A follow-up and costs 0.18. Neither policy can force identification in the independent-bias case. The narrow shared case uses one 0.90 A reading. Charging for both actions of a forced pair would overstate the benefit of adaptation there.

Equal-worst-cost reversed pairs in the wide shared cases can expose singleton outcomes after the first reading. Providing both schedules with early stopping preserves the worst-case comparison. No expected-cost or physical control conclusion follows. [Manifest](runs/manifest.json) records paired exact agreement. R03 remains blocked.
