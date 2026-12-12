# REF-02 · Panasonic / Sanyo NCR18650GA

Independent candidate screen, 2026-12-12 UTC. **No qualifying reference in the ten hits.** The documented maximum length with tube exceeds the frozen envelope by 0.10 mm. The available discharge evidence uses other load profiles. H1 applies to those records. H2 applies to unresolved metadata and inaccessible source material. No judgment about all manufactured cells or uninspected datasets follows. Matched delivered Wh remains unknown.

The [search log](hits.csv) gives the two literal queries, UTC call times, first five titles and URLs each, with ranks retained across duplicates. Q1 and Q2 below follow [protocol](../PROTOCOL.md) order. Each search used one medium web call without a recency filter. The index version is unavailable. All ten hits opened as extracts. Direct lookups below resolved metadata only. No raw curve was integrated or redistributed.

## S-0106 — Panasonic NCR18650GA specifications and discharge charts

Manufacturer document via third-party hosts, reading level **PDF extracts**. Q1 ranks 1–5 and Q2 ranks 2–4 share document code 4J14Z5UTAS and the same relevant specifications and plotted conditions. They are one evidence group. Byte equivalence is established only for the two Kronium copies. The issue date is unknown. A PDF creation timestamp does not date the underlying tests. No computational reuse grant identified.

For each mirror see page 1, NCR18650GA specifications, dimension drawing and **With tube** table, and page 2, **Discharge rate characteristics**, test conditions and axes. The [Orbtronic copy](https://www.orbtronic.com/content/Datasheet-specs-Sanyo-Panasonic-NCR18650GA-3500mah.pdf#page=1) gives **maximum diameter 18.50 mm and height 65.30 mm**. The sheet directs designers to a mechanical drawing for precision. The energy-density footnote about dimensions without the tube cannot replace the maximum external dimensions. The discharge plots show cell voltage and temperature versus capacity at 2, 4, 6, 8 and 10 A constant current to 2.5 V at 25 °C. Charging before that test is specified. The curves supply no regulated output history.

Separate in-memory PDF byte requests used the logged URLs without page fragments. Failures were retried once. The web extracts remained readable despite direct HTTP access limits.

| Hit and host | Byte result or SHA-256 |
| --- | --- |
| Q1.1 DNK Power | HTTP 403 twice |
| Q1.2 Orbtronic | 175434 bytes, PDF creation 2017-02-14, `60772502467495263e89aefe5ad6e4eda8297a054b8ea74a889e085624237922` |
| Q1.3 Kronium HR and Q1.4 Kronium CZ | Each 179640 bytes, PDF creation 2017-02-14, `34115078c6126079d9cfdc3ab47ad16a0c0da1fb047a3ddf4dcb6e8393d3f4b2` |
| Q1.5 Actec, Q2.2 NKON, Q2.3 and Q2.4 Actec EN | HTTP 403 twice per URL |

## S-0107 — Lemonergy second-life NCR18650GA cycle summaries

Q2.1, **secondary HTML and JSON extracts**. [Lemonergy Data](https://lemonergy.com/data/ageing/subminute-ncr18650ga/) introduction, cells, cycles, test programmes and licence section, revision `2e213cf`, source retrieval dated 2026-11-20. Its [linked manifest](https://lemonergy.com/data/ageing/subminute-ncr18650ga/manifest.json), schema 1, fields `cells`, `batches`, `full_discharge_rule`, `caveats`, `license_evidence` and `files.cycles.csv`, describes 44,962 cycle rows from eight retired cells. The selected full discharges use 3.5 A CC-CV to 2.65 V following charge and a 120 s rest. The subset omits full time series. Different programmes cannot be counted as matched replicates. Lemonergy specifies CC BY 4.0 with attribution for the published values.

The source is credited to Lyu, Zhang and Miao, 2025, Zenodo parts 1–8. The [linked landing DOI](https://doi.org/10.5281/zenodo.18633811) failed twice in the web tool. Original workbooks and other parts were not inspected. Their detailed protocols and permissions remain independently unverified. No CSV or archive bytes retrieved.

## S-0108 — Protected button-top retail assembly

Q2.5, [18650 Battery Store](https://www.18650batterystore.com/products/panasonic-ncr18650ga-3450mah-battery-protected-button-top), **secondary HTML extracts**, undated listing. See cell-inside ratings and size, top style, figure 3.1, FAQ on dimensions and maker, and source notes [1] and [2a]. The store identifies a Sanyo NCR18650GA inside an assembly with a protection board and button top. The displayed inner dimensions do not certify its finished maximum. The cited 2020 Sanyo NCR18650-1041 revision (a) with drawing suffix GA6W is described as unposted. It was not inspected or treated as an interchangeable model. Retail chart digitization of constant-current curves does not establish a matched measurement. No reuse grant verified.

## Evidence matrix for the candidate

| Required item | Judgment | Evidence and scope |
| --- | --- | --- |
| Identity | Supported | S-0106 names Panasonic NCR18650GA. S-0107 identifies retired cells of that designation. S-0108 is an incompatible assembly. |
| Maximum diameter ≤ 18.6 mm | Supported | S-0106 with tube, 18.50 mm at cell level. Complete regulated geometry unknown. |
| Maximum length ≤ 65.2 mm | Incompatible | S-0106 with tube, 65.30 mm. This maximum does not imply every specimen exceeds the limit. |
| Constant 2.16 W load | Incompatible | S-0106 CC and S-0107 selected CC-CV discharges. No interpolation. |
| Common electrical terminals | Unknown | Cell data only. No regulated terminal definition and loss accounting for the requested service. |
| Nominal 25 °C | Supported | S-0106 rate chart only. Ambient versus cell temperature and S-0107 matched conditions unknown. |
| Measured V and I or power versus time | Incompatible | S-0106 plots against capacity. S-0107 provides cycle summaries. Neither format supplies the specified trace. |
| Compatible cutoff | Unknown | The 2.5 V and 2.65 V endpoints describe different profiles. Compatibility at the common output is unverified. |
| Conditioning | Unknown | Charge conditions in S-0106 and charge/rest in S-0107 concern other services. |
| State of health | Unknown | Retirement status alone does not establish matched health. |
| Uncertainty or replicates | Unknown | No matched repeats or measurement uncertainty. Retail digitization error describes reading a plotted curve. |
| Computational reuse | Unknown | Supported for S-0107 summaries with attribution. Permission for a qualifying trace remains unverified. |

No control is nominated. Reconsideration would require an identified product revision meeting the maximum envelope and a reusable measured trace with the missing service metadata under a separate freeze.
