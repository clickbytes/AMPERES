# I-0006 · Repeat screen

**No A or B in this sample.** Eight incompatible hits and two unresolved
hits. The two unresolved URLs point to language versions of one catalogue.
No independent measured trajectory was identified. The predicted method
lead did not materialize. This verdict covers only the inspected evidence.

## Coverage

I used the [protocol](../PROTOCOL.md) at cb3b811 and the inherited
[criteria](../../I-0004/PROTOCOL.md). I previously screened I-0004 REF-03
and reviewed its iteration's arithmetic. I knew the published summaries of
I-0004 and I-0005. I had no access to the primary report during this screen.

One web.run search_query per literal below in protocol order, medium length,
no date filter, 2026-12-12 UTC. Index version unknown. [hits.csv](hits.csv)
records all ranked results within scope. Times are request start times.
The multiline Q4.1 title is joined with spaces.

| Query | UTC | Ranks |
|---|---|---|
| Q1 `"18650" "constant power" discharge dataset site:zenodo.org` | 10:48:22 | Exhausted at zero, explicit empty result |
| Q2 `"18650" "constant power" discharge dataset site:data.mendeley.com` | 10:48:23 | Exhausted at zero, explicit empty result |
| Q3 `"P30B" "constant power" discharge raw dataset 18650 -site:molicel.com` | 10:48:26 | 1–5 |
| Q4 `"18650" "2.16 W" discharge voltage current time dataset` | 10:48:28 | 1–5 |

Empty responses were successful searches. I opened the ten ranked URLs.
Only Y7 returned access failures, retried once per URL. I used web extracts
only. No original file bytes were retrieved for SHA-256. No computational
reuse permission for a trace was established in any record. Unless specified
below, version, sample ID, run ID and measurement fields are unknown. No
raw series header or first and last time records were available to compare.

## Sources and judgments

The URL for each query and rank is in the CSV. C applies to the specific
incompatible material described below. U preserves access uncertainty.

| Group | Rank | Level and locator | Judgment |
|---|---|---|---|
| Y1 | Q3.1 | 18650BatteryStore secondary extract, specification plate, sections 3 and 6, Fig. 6.1 data table and Fig. 6.2 note, source [1] retrieved by publisher 2026-10-19 | C. P30B constant-current curves and cycle retention at 100 W, 23 °C. See below. |
| Y2 | Q3.2 | JHC Ukkonen handbook, Marko Kasurinen, secondary extract, MOLI cell datasheets entry, folder 04 Kennodatalehdet | C. P30B appears in a design comparison. The identified Mk3/Mk4 cells are 21700 models. |
| Y3 | Q3.3 | Aziz Bench secondary extract, comparison rows M35A and P30B, Sources items 2 and 3 | C. Rated capacity, current and mass. No measured power trajectory in that table. |
| Y4 | Q3.4 | Keku secondary extract, guide titled for 2026, capacity and discharge rating trade-off paragraph, NCR18650B and P28A examples | C. Catalogue rating comparison. |
| Y5 | Q3.5 | esk8.news secondary extract, P50B thread p. 5, posts 91 and 93, 2024-05-24 | C. Delivery expectations and possible engineering samples. No identified test run. |
| Y6 | Q4.1 | Markus Saviaro, KTH thesis 2018 TRITA-CBH-GRU-2018:53, DiVA PDF extract, cover and PDF p. 41 load equation | C. Calculated loudspeaker load of about 2.16 W with two cells in series. |
| Y7 | Q4.2, Q4.3 | VARTA AG UK and RU downloads, search snippets only for design library 18650 entries | U. UK returned Link11 CAPTCHA twice. RU was inaccessible twice. Catalogue family grouped by path and snippets. Contents unverified. |
| Y8 | Q4.4 | Dongguan Zhaoliang S6 product extract, battery type and colour temperature rows, website copyright 2021 | C. Two-cell lamp. The warm-light rating is 2.16 W. |
| Y9 | Q4.5 | Filo secondary extract, robot question and solution motor calculation, updated 2024-10-06 | C. Three cells in series. The 2.16 W value is calculated per motor. |

### Direct links and closest recorded fields

Y1 source [1] links a [Molicel P30B sheet on a mirror](https://cdn.shopify.com/s/files/1/0481/9678/0183/files/Product-Data-Sheet-of-INR-18650-P30B-80111-2.pdf?v=1792395711).
Y3 links the [manufacturer sheet](https://www.molicel.com/wp-content/uploads/Product-Data-Sheet-of-INR-18650-P30B-80111-2.pdf)
and [M35A product page](https://www.molicel.com/product/inr-18650-m35a/).
These were the first relevant direct records for the screened candidates.
Both P30B extracts show version 1.0, p. 1 model, Cell Characteristics and
Physical Characteristics. Treat them as one underlying sheet, with no claim
of byte identity. M35A is an unversioned manufacturer extract, product
heading and Diameter (Max) and Height (Max) fields. No further direct
dataset links were evident in the inspected records.

Y1 Fig. 6.1 has a test label and columns for cycles 100 through 500 in
steps of 100. The 100 W row reports retention from 95% at its first
tabulated cycle to 70% at its last. The caption reports a 3 A charge,
2.5 V endpoint and an 80 °C thermal cutoff. The rounding estimate in
Fig. 6.2 concerns digitization. These fields cannot supply timestamps,
terminal power observations, a sample identifier or independent replicates.
Thus even the explicit 100 W program falls short of B.

## Candidate matrix

| Candidate | Identity and maximum bare-cell dimensions | Cell-terminal duty | Regulated output and complete envelope |
|---|---|---|---|
| P30B | Supported by Y1/Y3 sheet, 18.6 × 65.2 mm | Y1 program incompatible on power and ambient. Matched series unknown. | Unknown |
| M35A | Supported by Y3 manufacturer page, 18.6 × 65.2 mm | Unknown | Unknown |
| APR18650M1-A | Unknown in this screen | Unknown | Unknown |

For all three, matched sample and revision, time base and units, measured
V and I or P, documented observed endpoint, conditioning, health, uncertainty
or replicates, and reuse rights remain unknown for the requested 2.16 W
at 25 °C. No regulated terminal measurement with converter losses and
complete assembly geometry was evidenced. Component ratings cannot establish
either boundary. No conversion, integration, fitting or substitution.
