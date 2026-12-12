# I-0005 · Primary M35A screen

Independent primary reviewer, 2026-12-12 UTC. I used the [frozen protocol](../PROTOCOL.md) at 9471296 without consulting the repeat reviewer’s materials. [Ranked hits](hits.csv) record both literal queries in protocol order (Q1 then Q2), UTC call times and all first five URLs per query, including repeated hits. Two medium searches without recency limits. Index version unknown. Only ranked URLs were opened.

**Primary judgment.** H1 for bare-cell dimensions, subject to independent confirmation. The maximum diameter of 18.6 mm and maximum height of 65.2 mm equal both inclusive limits. No inspected revision contradicts those dimensions. The published typical energies of 12.4 and 12.5 Wh both exceed REF-01’s nominal 10.8 Wh. The precise typical energy and capacity differ by publication. Leave selection blocked until the applicable revision is reconciled. No qualifying measured series was identified and matched delivered Wh remains unknown.

## S-0136 — Molicel INR-18650-M35A product listing

Q1.1, [manufacturer HTML](https://www.molicel.com/product/inr-18650-m35a/), extract, undated and unversioned. Model heading and fields for nominal voltage, typical capacity, maximum diameter and maximum height. Reports 3.6 V and 3.5 Ah with both maxima as above. No energy was inferred from rounded web fields.

## S-0137 — Molicel 80096 version 1.4

Q1.2 and Q2.5 are the same [manufacturer PDF](https://www.molicel.com/wp-content/uploads/INR18650M35A_1.4_Product-Data-Sheet-of-INR-18650-M35A-80096.pdf#page=1). Q1.3 is the regional mirror grouped by model, version and dimensions. PDF extracts, page 1, model line, cell specifications capacity and voltage rows, physical dimensions table, discharge rate and temperature charts, and version footer. Both maxima agree with S-0136. Q1.2 reports 3450 mAh and 12.5 Wh typical, 3350 mAh and 11.9 Wh minimum. The rate plot is voltage versus capacity at 23 °C with fixed current levels.

## S-0138 — Molicel 80096 V3

Q1.4 and Q2.3 duplicate one manufacturer PDF URL. Extract, page 1, capacity, physical dimensions and discharge rate chart. Both maxima agree. Typical 3450 mAh and 12.5 Wh. Discharge curves at 23 °C include 0.68, 1.7, 3.4 and 10 A current magnitudes against capacity.

## S-0139 — Molicel 80096 V2

Q1.5, manufacturer PDF extract, page 1, capacity, physical dimensions and discharge rate chart. Same maxima, typical 3500 mAh and 12.5 Wh. Rate chart at 23 °C. The capacity differs from S-0137 and S-0138.

## S-0140 — COTS Li-ion Strategic Reserve Update

Q2.1 and Q2.2, [NASA NTRS 20210024704](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf#page=10), Eric Darcy, NASA-JSC, 2021 Aerospace Battery Workshop. PDF extracts, title slide and page 10, SRI M35A temperature test heading, legend, axes and test conditions. Three cells tested, typical voltage profiles versus discharge capacity. The 25 °C case uses a 0.35 A discharge to 2.5 V following 0.35 A charging to 4.20 V and taper to 50 mA. The temperature condition is relevant but the fixed current fails the load requirement. Both URLs returned identical 3958365-byte PDFs, creation metadata 2021-12-02, SHA-256 `53026ece0114e04c767fae0459f1eb50352cae08ece4f5f732c050ff29cd40c5`.

## S-0141 — Molicel 80096 V1

Q2.4, manufacturer PDF extract, page 1, model line, capacity, dimensions and discharge rate chart. Same maxima. Typical 3450 mAh and 12.4 Wh. The energy differs from S-0137 through S-0139. The 23 °C rate chart uses fixed current levels.

## Access and eligibility

All ranked web extracts opened. For the five distinct Molicel PDF URLs, direct byte retrieval failed TLS certificate verification twice each (missing subject key identifier). No manufacturer file hashes available. Manufacturer issue dates unverified. V1, V2 and V3 are filename labels. No computational reuse permission for measured series was established from the inspected sources. No trace was integrated or redistributed.

| Requirement | Assessment |
| --- | --- |
| Identity and maximum dimensions | Supported for the named cell by S-0136 through S-0139 and S-0141. Regulated assembly geometry unknown. |
| 2.16 W constant power | Incompatible with the inspected discharge charts, which use fixed current. |
| Common terminals | Unknown. Cell charts give no regulated output history or conversion losses. |
| Nominal 25 °C | Supported in S-0140. Manufacturer rate charts at 23 °C are incompatible. |
| Time series permitting Wh calculation | Incompatible chart format. Discharge capacity is the horizontal variable. Accessible matched raw samples unknown. |
| Compatible cutoff | Unknown at the requested boundary. A 2.5 V endpoint under another load is insufficient. |
| Conditioning and health | Charge procedures partly documented. Matched conditioning and state of health unknown. |
| Uncertainty or replicates | Three test cells reported in S-0140 under another load. Matched replicates or uncertainty unknown. |
| Reuse rights | Unknown for qualifying measurements. |

No evidence here supports a device performance ranking or lifting the R03 block.
