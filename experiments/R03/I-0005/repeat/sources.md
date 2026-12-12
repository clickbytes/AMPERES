# Independent repeat · INR-18650-M35A

**Geometry supports H1. Full eligibility remains blocked.** Y2 identifies
the exact bare cell and specifies maximum diameter 18.6 mm and maximum
height 65.2 mm. Both equal the allowed limits. All other screened
manufacturer editions agree on these two fields. This gives no allowance
for additional hardware. Independent confirmation is still required.

The printed typical energies in Y2–Y4 and Y6 all exceed the REF-01 nominal
10.8 Wh. They disagree on the exact rating. The 2019 file gives 12.4 Wh
and later files 12.5 Wh. Typical mAh also varies. Neither a common rating
across editions nor an explanation for the change is assumed. The direction
of the nominal comparison and the geometry are invariant. Retain revision
identity before selecting a specific rating. Matched delivered Wh are unknown.

## Search and reading limits

I followed the [frozen protocol](../PROTOCOL.md) without seeing the primary
reviewer's records. The [log](hits.csv) gives the two literal queries in
order, UTC start times and locators by rank. Both calls used medium length,
no recency filter and the first five URLs. The index version is unknown.
Accessed 2026-12-12 UTC. All eight distinct URLs opened and returned bytes
on direct HTTPS retrieval. No access failures. SHA-256 grouping gives six
distinct objects. No curve was integrated or copied.

Reading level for each record is **extract**. I used indexed text and chart
descriptions, direct PDF text and file metadata. Dates below are PDF creation
dates, which need not equal publication dates. No explicit computational
reuse permission for a compatible series was identified in any inspected
locator. Permission is **unknown** for all six.

## Y1 — Molicel product page

Q1 rank 1, [Molicel](https://www.molicel.com/product/inr-18650-m35a/), undated HTML, no revision shown.
Model, nominal voltage, typical capacity and both maximum dimension fields.
The listing gives 3.5 Ah and 3.6 V. I use the printed sheet energies for
the nominal comparison without deriving energy from rounded fields.
SHA-256 `638487750c54e0707afbd0bc90fc914a1647d167edeb9aed12fb0183ade90400`.

## Y2 — Molicel product data sheet, version 1.4

Q1 ranks [2](https://www.molicel.com/wp-content/uploads/INR18650M35A_1.4_Product-Data-Sheet-of-INR-18650-M35A-80096.pdf#page=1) and [3](https://www.molicel.com/cn/wp-content/uploads/INR18650M35A_1.4_Product-Data-Sheet-of-INR-18650-M35A-80096.pdf#page=1), Q2 rank 5 repeats
Q1 rank 2. Identical Molicel PDFs dated 2023-06-14. Page 1 model heading,
cell and physical characteristics tables, discharge rate and temperature
charts, cycle chart and version footer. Typical 3450 mAh and 12.5 Wh.
Both maxima are explicit. The discharge rate graph at 23 °C gives voltage
versus capacity for current loads. The time axis on the charge graph
concerns a different phase.
SHA-256 `f05384b153f1d6bf37382bea09191321adb14138395a6610d509091449c9a562`.

## Y3 — Molicel V3 file

[Q1 rank 4](https://www.molicel.com/wp-content/uploads/INR18650M35A-V3-80096.pdf#page=1) repeated at Q2 rank 3. Molicel, 2021-04-20.
Page 1 model and characteristics tables. Typical 3450 mAh and 12.5 Wh,
both maxima as Y2. V3 is a filename identifier.
SHA-256 `eaad36071327150b21b9b8ae351bf68525804d319d1c89ff789c340d43140ee6`.

## Y4 — Molicel V2 file

[Q1 rank 5](https://www.molicel.com/wp-content/uploads/INR18650M35A-V2-80096.pdf#page=1), Molicel, 2020-03-06.
Page 1 model and characteristics tables. Typical 3500 mAh and 12.5 Wh,
both maxima as Y2. V2 is a filename identifier.
SHA-256 `3e9929f1891e168d9a850270addc745266ae697106bc1fef684cd8c3e96b17aa`.

## Y5 — COTS Li-ion Strategic Reserve

Q2 ranks [1](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf#page=10) and [2](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf?attachment=true#page=10). NASA NTRS
20210024704, 2021 workshop posting, 2021-12-02. Identical PDFs. M35A
temperature test slide at the page 10 links, plot heading, legend and
test conditions. The SRI series includes 25 °C and describes three cells,
with 0.35 A discharge to 2.5 V at that temperature. The axes show voltage
and temperature against capacity. Distinguish the manufacturer inset from
the separate SRI test. This is a useful near match on temperature only.
SHA-256 `53026ece0114e04c767fae0459f1eb50352cae08ece4f5f732c050ff29cd40c5`.

## Y6 — Molicel V1 file

[Q2 rank 4](https://www.molicel.com/cn/wp-content/uploads/INR18650M35A-V1-80096.pdf#page=1), Molicel, 2019-08-28.
Page 1 model and characteristics tables. Typical 3450 mAh and 12.4 Wh,
both maxima as Y2. V1 is a filename identifier.
SHA-256 `93e34296276c9edf1bce7b4ec0fc2106558aa677d513d879b739de396cbbbdef`.

## Service evidence

| Requirement | Judgment | Reason |
| --- | --- | --- |
| Exact identity and bare maximum envelope | Supported | Y1–Y4 and Y6 agree on model and limits. |
| Cell versus regulated boundary | Unknown | Bare cells only. No matched electrical terminals or regulated service demonstrated. |
| Nominal 25 °C | Supported separately | Y5 at a different load. Y2 rate chart is at 23 °C. |
| 2.16 W constant power | Incompatible | Y2 and Y5 use current loads. No matched setpoint found in the remaining extracts. |
| V and I or power versus time | Incompatible | The cited discharge plots have a capacity axis. No matched time series identified. |
| Compatible cutoff | Unknown | Y5 documents the endpoint for another load. |
| Conditioning and health | Unknown | Y5 gives a charge program for other tests. No matched sample history or health. |
| Replicates or uncertainty | Unknown | Y5's three cells concern a different duty. |
| Reuse | Unknown | No qualifying series with explicit permission identified. |

This screen cannot exclude an uninspected dataset or qualify a replacement.
