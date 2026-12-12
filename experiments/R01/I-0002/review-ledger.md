# Independent review of the synthetic ledger and capture

2026-12-12 UTC · Signed by the atlas author. I prepared the literature atlas only. I first read the checker, synthetic inputs, hand labels and outputs after the two runs. I am independent of the checker and fixture authors. The atlas needs a separate content review. I did not rerun or import the checker.

## Evidence integrity

The [protocol](PROTOCOL.md) was frozen at `1019bcf`, the [checker](check.py) and [capture wrapper](capture.py) recorded at `26b44d6`, and the input revision sealed at `486f193a321e177a6a9038f7eb3704769e3cd9b4`. I compared all six [sealed files](inputs.json) and the seal itself byte for byte with that Git revision and recomputed their SHA-256 digests. They match the seal and [run manifest](runs/manifest.json). The wrapper rejects a changed seal or committed input and creates a fresh run directory. It records both runs before testing their agreement.

I independently checked the four output digests and compared the two raw streams. Both recorded exits are zero, both error streams empty, and [first](runs/first.stdout) and [repeat](runs/repeat.stdout) stdout are identical at 17,087 bytes each. The 18 unique IDs occur in [fixture](fixtures.json) order. Every reported result and embedded expectation matches the corresponding [sealed label](expected.json), including null projections. Counts are seven closed, three external, three open, four invalid and one unknown.

## Manual traces

For F01 and F02 the ordered occupied tokens follow AMRG → BNSG → BNSH → AMSH → AMRG. Each store holds 5 J at the start of discharge and zero at its end. For each phase the B column is a count. The three transfer columns are in J.

| Phase | B | Terminal in | Terminal out | Heat out |
| --- | ---: | ---: | ---: | ---: |
| Charge | 1 | 10 | 0 | 0 |
| Hold | 1 | 0 | 0 | 0 |
| Discharge | 0 | 0 | 5 | 5 |
| Reset | 0 | 0 | 0 | 0 |

F01 routes configuration energy to the terminal and mediator energy to heat. F02 reverses the destinations. Both restore every inventory. This pair alone disproves uniqueness on the admitted finite set. I checked the actual comparator fields directly. Both rows contain the two distinct pooled labels and return `unknown`. Coverage counts alone would not demonstrate abstention.

| Cases | Hand check against the raw report |
| --- | --- |
| F03, F08, F09, F18 | F03 exports all 7 J as heat. F08 explicitly records no transfers. Both close with no terminal source. A missing hold list in F09 leaves an unknown trajectory. An explicit zero amount in F18 violates strict positivity. |
| F04–F06 | Light supplies 8 J split into 1 J hold heat, 5 J discharge heat and 2 J terminal output. F05 combines 4 J mechanical and 1 J terminal input to supply 3 J electrical and 2 J thermal output. F06 takes 9 J heat and returns 7 J heat plus 2 J electrical. All three are external. |
| F07 | Two B tokens persist through hold. After 2 J heat loss, the configuration has 7 J and the mediator 3 J. Both supply the terminal, totaling 9 J, with 1 J more to heat. |
| F10, F11, F15 | S remains instead of R, H instead of G, or 1 J remains in the configuration, respectively. All three are open despite other restored quantities. |
| F12, F14 | F12 consumes unavailable B before any production. F14 changes pair totals AB and MN from (1,1) to (0,2). Later cancellation cannot fix the invalid prefix. |
| F13, F16 | The first mediator withdrawal in F13 precedes its 4 J credit. F16 credits before withdrawal, closes and correctly names the mediator as last supplier even though the configuration provided the energy upstream. |
| F17 | The hold diverts 1 of 6 J to the mediator. Two transfers of 2 and 3 J yield one configuration attribution. Reset imports another 1 J, then exports 2 J to heat. Total terminal input is 7 J. |

## Recommendation

The synthetic projection, labeling, control coverage and reproducibility conditions pass for the supplied set. The pooling comparator reads the labels of closed witnesses in the sample. Unique entries say nothing about unobserved histories. The checker presupposes internal transfers, tests no equation of state and does not establish feasibility of energy conversion, including F06. Its atlas checks cover structure only. Neither this review nor the two deterministic executions independently validate any material, source attribution in a real cell or physical performance.
