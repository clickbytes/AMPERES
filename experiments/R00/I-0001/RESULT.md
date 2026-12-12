# R00 · What survives the prior-art screen?

**The broad directions have precedents.** Keep one experimental distinction open. Does actively controlling access to a configurational pathway increase net electrical delivery after holding, counter-reaction and reset, compared with leaving the same mixture continuously coupled?

## Search and reproducibility

The [frozen protocol](FROZEN.md) precedes retrieval in commit 744dd02. The [search register](search_log.csv) has nine primary and six separately executed repeat queries. The [69-row comparison](comparison.csv) includes contrasts, supplementary sources and one provisional article S-0027 excluded from dated inference. Counts below describe the first five URLs per query, not global database totals.

| Lane | Ranked hits | Retained identities in primary screen | Reading record |
| --- | ---: | ---: | --- |
| A · molecular storage | 15 | 11 works | [Studies](A/sources.md), [retrieval](A/notes.md) |
| B · patents | 15 | 13 displayed families, ten linked priority groups | [Claims](B/sources.md), [family notes](B/notes.md) |
| C · inverse methods | 15 | 10 works | [Models](C/sources.md), [retrieval](C/notes.md), [additional checks](C/supplement.md) |
| Repeat of A and B | 30 | 11 works and ten displayed families | [Separate extraction](repeat/sources.md), [reconciliation and X04 comparison](reconciliation.md) |

Use Python 3.10+ from the repository root to regenerate or check the primary tables from the retained data. These commands do not replay the changing search index.

```sh
python experiments/R00/I-0001/assemble.py --write
python experiments/R00/I-0001/assemble.py
```

The check ran under Windows and Python 3.14.7. Metadata, reading levels, access failures and locators are retained. The searches used one ranked index, with targeted publisher checks. They do not establish priority, freedom to operate or experimental replication.

## Adjudication

| Proposed distinction | Earlier evidence | Consequence |
| --- | --- | --- |
| Recover electrical output via an alternate reaction path | S-0020 reports discharge from a hindered dimer after mediator addition. S-0069 describes the related initial control. | The positive prediction has a witness in the broader bond-conversion class. A same-molecule configurational store is a narrower question. The [equation and capacity check](primary-check.md) restricts reuse. |
| Convert isomer strain directly into electricity | S-0036 Fig. 1b proposes electrode coupling after photocharging. S-0035 discusses that proposal. S-0033 uses a thermal intermediate. | Stop claiming novelty for the concept. A proposal and a heat conversion experiment cannot establish rechargeable terminal work. |
| Reconfigure a redox store or restore its capacity | S-0041 pulse regeneration, S-0048 potential matching, S-0055 diazene redox, S-0077 and S-0078 light input | Treat these as controls. Coulombs, open-circuit potentials, mediator addition and externally powered cycles carry different information. |
| Infer properties from a target | S-0058 thermal process targeting, S-0062 constrained composition search, S-0067 SolidPAC and S-0070 conditional reconstruction | Generic inverse design is established. H6 predictive advantage remains untested. All five C2 hits describe one DOI. Incomplete method access for S-0058 and S-0067 blocks a broader novelty decision. |

## Test that would distinguish the remaining alternatives

Freeze the input budget, initial inventory, health, complete bounding volume, retention interval, duty and cutoffs. Compare switched access with optimized direct, mediator-only and always-mediated controls, including switching hardware in the envelope. In the switched versus continuous pair fix the composition as well. Report signed terminal Wh over the same service with externally supplied controls and reset accounted for exactly once. Disclose gross delivery and inputs separately. Prevent use of different residual inventories as apparent gains.

For each matched case let Δ be switched net Wh minus the strongest eligible control. An upper bound ≤ 0 falsifies a positive advantage in that case. An interval spanning zero is inconclusive. A positive lower bound still requires independent confirmation and all later device gates. No matched effect has been estimated.

Before any such comparison, test whether an explicit state graph can keep two observationally indistinguishable histories separate when the energy actually came from different reservoirs. A graph that assigns work to the configuration solely because discharge coincides with reversion would fail that test.
