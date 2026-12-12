# I-0027 · Primary M1B companion and sheet screen

I proposed this lead from existing records. I followed [484a15f](../PROTOCOL.md) independently. [Access log](hits.csv) includes UTC starts, exact locators, retries and SHA-256 for both successful direct bodies. Total directly read was 550128 bytes under the 10 MiB limit. Redirect and error bodies were not read. Indexed text supplies no original file bytes. No other queries, article links, raw samples or contacts.

## S-0207 — Companion DOI

The [DOI](https://doi.org/10.1016/j.jpowsour.2024.235813) returned an HTTP Location pointing to S-0210. Reading level is redirect metadata only. The DOI was listed by [S-0179](../../I-0012/primary/sources.md) for the UConn record, which reports 64 Lithium Werks APR18650M1B cells under 11 conditions with 1 Hz records and CC BY 4.0 terms. These facts remain inherited from the catalogue. The DOI resolver does not independently confirm the sample identity or article edition.

## S-0208 — Lithium Werks June 2021

[Master Instruments mirror, S-0122](https://www.master-instruments.com.au/file/61900/1/A123-APR18650M1A.pdf#page=2), text extract, p. 2 specification heading, discharge profiles, Mechanical, part number and footer. The filename says M1A. The extracted body labels the specification and plots APR18650M1B, part 300749-006, SF000006 rev 2. Record this as a conditional reading of the body only. The filename discrepancy leaves the locator ambiguous for certification. No drawing or original bytes verified.

Mechanical lists diameter 18.3 ± 0.2 mm and length 64.95 ± 0.2 mm. Their upper tolerance limits are 18.50 and 65.15 mm. Typical capacity is 1.2 Ah at 23 °C. Discharge plots against Ah show C-rate profiles at 23 °C. The table gives 2 V minimum and 1.6 V for an HPPC pulse. Neither is an observed endpoint for a UConn sample.

## S-0209 — Lithium Werks August 2018

[Akku500 mirror, S-0127](https://www.akku500.de/media/ff/60/f9/1759783838/APR18650M1_Datenblatt.pdf?ts=1759783838#page=2), original mirror PDF bytes, both pages' machine-extracted text. No graphical drawing verification. Page 2 heading identifies APR18650m1B, part 300749-006. The Mechanical table gives diameter 18.2 ± 0.2 mm and length 64.95 ± 0.2 mm. Upper tolerance limits are 18.40 and 65.15 mm. Nominal capacity 1.1 Ah and minimum voltage 2 V appear in tables. The 1C/1C cycle rating and operating temperature limits do not establish any specimen's thermal setpoint, discharge mode or cutoff.

## S-0210 — Publisher routing page

The first follow-up, [Elsevier Linking Hub](https://linkinghub.elsevier.com/retrieve/pii/S0378775324017658), returned a redirect HTML page. Inspected the header and refresh target only. The encoded Redirect parameter specified the public ScienceDirect article URL S-0211. No article text or release information verified here.

## S-0211 — ScienceDirect destination

The second follow-up, [ScienceDirect PII S0378775324017658](https://www.sciencedirect.com/science/article/pii/S0378775324017658?via%3Dihub), was inaccessible. The web service displayed an appended equals sign on the query in its error. Direct retry of the decoded target returned HTTP 403. No article metadata, abstract, full text or supplements were read. Article and supplement reuse terms remain unknown.

## Disposition

The two body texts report different diameter tolerancing centers and capacity ratings under the same part number. Each edition's stated upper limits fall within the bare-cell limits considered separately. Neither establishes the UConn lot's revision, its maximum dimensions, occupied volume or complete regulated assembly fit. Do not select an edition by nominal capacity or transfer values to M1-A.

No new evidence of the cohort's ambient temperature, measurement location, exact load, preparation, health, cutoff, time channels or uncertainty. No newly accessible run or reuse grant was identified. The predicted independent corroboration of catalogue genealogy remains unresolved. The other predicted gaps persist. Leave A, B and calibration unqualified and R03 blocked.
