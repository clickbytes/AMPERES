# M35A fits the bare-cell envelope, with no qualifying trace yet

2026-12-12 UTC. [Protocol](PROTOCOL.md) frozen at 9471296. Both independent agent screenings support H1 for geometry only. Maximum 18.6 mm diameter and 65.2 mm height match both limits exactly. The documented cell maxima leave no guaranteed space for a converter or other additional enclosure.

## Reconciliation

The [primary](primary/hits.csv) and [repeat](repeat/hits.csv) searches agree at all ten ranks. Both use the same search index. Eight distinct URLs resolve to six source groups. Separate reviewers had no access to each other's records before submitting. Read the [primary evidence](primary/sources.md) and [repeat evidence](repeat/sources.md) for all eligibility fields, extract levels and hashes.

| Primary | Repeat | Assessment |
| --- | --- | --- |
| S-0136 | Y1 | Model and bare-cell maximum dimensions confirmed by manufacturer page |
| S-0137 | Y2 | Version 1.4 lists typical 12.5 Wh |
| S-0138 | Y3 | V3 filename, same maximum dimensions and typical 12.5 Wh |
| S-0139 | Y4 | V2 filename, same maximum dimensions and typical 12.5 Wh |
| S-0140 | Y5 | NASA reports fixed-current profiles for three cells including a 25 °C condition |
| S-0141 | Y6 | V1 filename, same maximum dimensions but typical 12.4 Wh |

The coordinator checked the manufacturer's dimension fields and all four document extracts. Published typical energies exceed the 10.8 Wh nominal anchor. Exact typical ratings vary across editions. Do not select one without a sample-to-document revision link. The primary byte requests for manufacturer PDFs failed certificate validation. The repeat reviewer obtained bytes. Agreement on dimensions is unaffected.

The coordinator's two web previews of the NASA source failed. Direct PDF retrieval succeeded, SHA-256 `53026ece0114e04c767fae0459f1eb50352cae08ece4f5f732c050ff29cd40c5`. [Page 10](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf#page=10) plots voltage against discharged capacity for 0.35 A. Holding current constant permits the power to vary with voltage. This cannot demonstrate the specified power trajectory.

## Scope of decision

Retain M35A as a candidate for further sourcing only. No geometry relaxation or substitution in REF-02. Peak or nominal rating cannot supply delivered Wh, converter losses, conditioning, health, uncertainty or a time series at the common boundary. The R03 block persists.
