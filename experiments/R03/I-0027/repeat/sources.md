# I-0027 · Independent M1B companion screen

**Catalogue identity supported, specimen revision unresolved.** Neither
the companion article's methods nor a matched trace was accessible within
this screen. The nominal capacities and maximum diameters differ between
the two M1B sheet editions despite a shared part number.

I followed [484a15f](../PROTOCOL.md) without seeing the primary screen.
I had previously screened the M1-A references and the M1B release in
I-0012. [Access log](hits.csv) uses UTC request starts on 2026-12-12.
Only one public article destination followed from the DOI. No archive,
measurement request, broader query, contact or fit. The sole original
response body obtained directly was 2,714 bytes of redirect HTML, below
the 10 MiB limit. The two successful PDF opens provided indexed extracts
without original PDF bytes or file hashes.

## Companion publication

Y1, DOI [10.1016/j.jpowsour.2024.235813](https://doi.org/10.1016/j.jpowsour.2024.235813).
The first web open failed. The sole HTTPS retry resolved by 302 to
[Elsevier Linking Hub](https://linkinghub.elsevier.com/retrieve/pii/S0378775324017658).
HTTP 200 returned a redirect document, SHA-256
`6367734546968c17a33f9076847398235fa7a6c5732ef0de668f87d57d10c7ad`.
I inspected its head and meta refresh destination. Y4 is the linked
[ScienceDirect article](https://www.sciencedirect.com/science/article/pii/S0378775324017658?via%3Dihub) for PII S0378775324017658.
Web access failed (the tool displayed a trailing equals sign on the query).
Direct HTTPS retry returned 403. No article text or supplementary record
was verified. The DOI landing and Y4 are one publication lead.

The [previous release review](../../I-0012/repeat/sources.md) links
Nowacki et al., Journal of Power Sources, 2025, and the 64-cell UConn
cohort. Its manufacturer designation, eleven groups, 1 Hz rate, reference
tests and licensing evidence remain prior metadata. This screen adds
no specimen-to-article crosswalk or confirmed programme, thermal setpoint,
sample temperature, observed endpoint or specimen-run supplement.

## Manufacturer-sheet extracts

Both mirrors identify Lithium Werks and part **300749-006** on page 2.
Upper limits below are the printed central dimension plus its positive
tolerance. They apply separately to the bare cell described by each sheet.

| Group and edition | Page 2 locator | Diameter and length in mm | Catalogue limits and context |
|---|---|---|---|
| Y2 [S-0122](https://www.master-instruments.com.au/file/61900/1/A123-APR18650M1A.pdf#page=2), June 2021 | Cell Data heading, Nominal Ratings, Discharging, Mechanical, Part Number, voltage profile caption and legend | 18.3 ± 0.2 and 64.95 ± 0.2, hence maxima **18.5 × 65.15** | M1B in body and graph despite M1A filename. Typical 1.2 Ah at 23 °C. Discharge curves by C-rate at 23 °C ambient. Minimum 2 V, pulse entry 1.6 V separately. |
| Y3 [S-0127](https://www.akku500.de/media/ff/60/f9/1759783838/APR18650M1_Datenblatt.pdf?ts=1759783838#page=2), August 2018 | Cell Data heading, Nominal Ratings, Discharging, Mechanical, Part Number and footer | 18.2 ± 0.2 and 64.95 ± 0.2, hence maxima **18.4 × 65.15** | M1B in body despite abbreviated M1 filename. Nominal 1.1 Ah. Continuous and pulse current ratings, minimum 2 V. Temperature range describes a specification. |

Both dimension pairs individually fit the 18.6 × 65.2 mm limits. The
June rating agrees with the prior secondary cohort label of 1.2 Ah.
That agreement cannot establish manufacturing edition, specimen lot
or a complete device envelope. The sheet temperatures and voltage
limits do not identify the cohort's test conditions or actual cutoff.
No transfer to M1-A, no 2.16 W or nominal 25 °C validation, and no new
evidence of a reusable calibration trajectory. R03 remains blocked.
