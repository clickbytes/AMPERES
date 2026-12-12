# R01 atlas review · I-0002

2026-12-12 UTC. **Disposition — pass for the four-family representation requirement.** This review covers the [atlas](atlas.json) and [boundary notes](atlas.md) at commit `486f193a321e177a6a9038f7eb3704769e3cd9b4`. It does not adjudicate the execution or stage as a whole.

I was the synthetic fixture and reference-label author. I first inspected the atlas for this review after the inputs were sealed and execution had been reported. I did not write the atlas, inspect checker code, rerun it or consult its results. I previously prepared the R00 records for S-0020 and S-0033. My comparison to those records is independent of the atlas author but shares the earlier extraction and model family. This is a source-consistency check, without independent reproduction or human peer review.

## Source checks

I matched all six [protocol](PROTOCOL.md) input blob IDs at `a9e9c59ca6e9ab56d350a0547ea6cbba4b603bbb` and compared the SHA-256 digests of the committed protocol and JSON atlas with [inputs.json](inputs.json). Both matched. I checked the following readings against the pinned records only. Counts are states / transitions / reservoirs / ports / explicit unknowns.

| Example | Counts | Evidence and limits |
| --- | --- | --- |
| R01-LI | 3 / 2 / 3 / 2 / 3 | [S-0001](../../../sources/S-0001.md), extract, establishes the rating basis. The [REF-01 anchor](../../../docs/BENCHMARK.md#anchor) supplies 3.0 Ah, 3.6 V, 18.6 mm maximum diameter and 65.2 mm maximum height. The service endpoints are abstractions. Delivered energy and inventory restoration remain unknown. |
| R01-MECH | 2 / 1 / 2 / 2 / 3 | [S-0005](../../../sources/S-0005.md), abstract, supports mechanical input and chemical storage. The graph stops there. Its unused electrical delivery port records a missing comparison measurement. No electrical output or free restoration is inferred. |
| R01-MED | 4 / 3 / 4 / 4 / 4 | [S-0020](../../R00/I-0001/A/sources.md), extract, Fig. 2d discussion, places 27S4CFL addition after charging. The 80–90% estimate concerns composition and approximately 1.1 V is discharge voltage. Matter crosses inward in mol and its energy requires a separate J entry. Neither the chemical half-life nor mixed cycling in Fig. 3 supplies missing hold, closure or attribution data. Fig. 5 supports identifying the counter pair at mechanism level only. |
| R01-PT | 4 / 3 / 4 / 3 / 3 | [S-0033](../../R00/I-0001/A/sources.md), abstract, AS29, supports stored sunlight, heat release and thermoelectric generation up to 0.1 nW. The electrical output and rejected heat are distinct. A power maximum without a time history cannot populate a J integral. |

## Contract and limitations

The JSON declares `amperes-atlas/1` and covers each permitted family once. The examples identify scale, boundary, conditions, units, source locator, counter-reaction status, storage or reset gaps and use limits. All nine transitions connect local state IDs. Named port references resolve locally. All eleven port directions agree with the inward-positive [accounting convention](../../../docs/PHYSICS.md#accounting). All port amounts and thirteen designated unknown values are null with individual reasons, consistent with the [data contract](../../../docs/DATA_MODEL.md).

The nonempty-list rule applies to the required example-level lists enumerated in the protocol. R01-PT also has an empty optional port-reference list on the internal heat-release transition. Both store and transducer are inside the boundary. Adding an external heat flow there would misclassify that transfer. The example itself declares three external ports. R01-MED reserves auxiliary work without assigning it to one particular transition. The Markdown explains both conventions.

The atlas does not supply balanced reaction equations, a calibrated relation between occupancy and energy, complete reset paths or evidence of useful work at matched service. The protocol expressly permits incomplete source abstractions. Any later quantitative reuse must address these gaps independently of the synthetic labels.
