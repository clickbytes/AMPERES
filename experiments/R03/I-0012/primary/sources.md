# I-0012 · Primary APR18650M1B review

Independent primary report, 2026-12-12 UTC. I used [17a8fcd](../PROTOCOL.md) and did not read the repeat report. I previously suggested this dataset based on I-0004 S-0126. [Access log](hits.csv) records both anchors, the original release, the derivative manifest and the two release file attempts, including retries. No general searches. No successful direct source byte retrieval, so no locally measured file hashes. All findings concern one data lineage.

**No A or B identified.** The original release confirms a measured time-series lead. Its accessible metadata and the derivative manifest locate candidate files. Calibration eligibility remains **unknown** because nominal 25 °C, the complete raw header and actual endpoints are unverified. These records do not establish matched work, a regulated boundary or a replacement for M1-A.

## S-0177 — Lemonergy UConn LFP ageing data

[Secondary HTML extract](https://lemonergy.com/data/ageing/uconn-reil-2025/), battery-data revision `2e213cf`, source retrieval listed 2026-11-11. Introduction, numbered groups 1 through 11, cycle fields, reference-test caveats and licence section. Group discharge rates are 1.5C or 2C, with depth of discharge of 60%, 80% or 100%. The reference discharge is reported at about 0.40 A to 2.0 V. This is separate from the cycling conditions. Cell temperature is reported absent from the source files. That leaves nominal ambient unresolved. Cycle summaries omit the within-run trajectory, including pulse segments.

## S-0178 — Manufacturer sheet anchor

[APR18650M1B PDF](https://a123batteries.com/product_images/uploaded_images/APR18650M1B.pdf), not read. Two web attempts failed. Publisher edition, both dimensional maxima and correspondence with the tested lot remain unknown. The filename and 18650 designation cannot certify fit.

## S-0179 — UConn-ISU-ILCC LFP/Gr Battery Aging Dataset

[UConn REIL Datasets record 1](https://digitalcommons.lib.uconn.edu/reil_datasets/1/), primary HTML extract, Nowacki et al., associated article dated February 2025, dataset revision unspecified. Abstract/Description identifies 64 LithiumWerks APR18650M1B cells across 11 conditions. It describes 1 Hz cycling and reference tests over 38 weeks, with reference performance checks roughly every 3.5 days, including constant-current pulses. The cohort endpoint is 80% remaining capacity. Terms of Use specify CC BY 4.0. The associated article DOI 10.1016/j.jpowsour.2024.235813 identifies the publication.

The attachment list below Recommended Citation includes README.txt, rpt_data.zip, cycling_part1.zip, cycling_part2.zip, CyclingParameters.csv, CITATION.bib and LICENSE.txt. I allocated the two release file links to the format and condition documents before considering any run. Both failed via web and returned HTTP 403 on direct retry. The bibliography and separate licence file were outside that budget. No multi-gigabyte ZIP was downloaded.

## S-0180 — Lemonergy source manifest

[Secondary JSON extract](https://lemonergy.com/data/ageing/uconn-reil-2025/manifest.json), schema 1. Inspected `cells`, `batches`, `archive`, `other_files` and the beginning of `source_files`. Archive hashes and member CRCs there are publisher-reported metadata. No file was independently verified. The derivative describes the same UConn release.

The first lexicographic condition listed is Group 1, six specimens cell_02 through cell_07, 2C CC-CV charge, 1.5C discharge, 60% depth. The following are the first candidate members for the first two distinct specimens, conditional on establishing calibration eligibility. A file part does not identify a complete run.

| Specimen | cycling_part1.zip | rpt_data.zip |
| --- | --- | --- |
| cell_02 | `cycling_cell_02_part00.csv` | `rpt_data/rpt_cell_02_part0.csv` |
| cell_03 | `cycling_cell_03_part00.csv` | `rpt_data/rpt_cell_03_part0.csv` |

No separate direct run links were established. All archive members, including the four listed, remain uninspected because no condition was verified eligible and the two release file slots were used. No actual first or last samples can be reported.

## Eligibility by field

| Field | Primary judgment |
| --- | --- |
| Identity and revision | APR18650M1B supported. Specific revision and lot unknown. |
| Maximum geometry | Unknown for both dimensions and complete assembly. |
| Setpoint | Described current-controlled conditions incompatible with 2.16 W or any qualifying fixed-power series. No unreported runs inferred. |
| Boundary and cutoff | Cell testing supported. Regulated output unknown. Only the secondary reference discharge gives the 2.0 V endpoint cited above. |
| Ambient and sample fields | 1 Hz stated. Nominal 25 °C, raw time, voltage, current or power fields with units and sample continuity unknown. |
| Conditioning and health | Group charge and cycling conditions reported secondarily. Run-specific preparation, initial health and exact cycle identities unverified. |
| Repeats and uncertainty | Multiple specimens in Group 1. Matched independent runs and instrument uncertainties unknown. |
| Rights and access | CC BY 4.0 supported by the primary listing. Actual sample inspection blocked. |

Keep the lead for a future bounded file review if access and temperature documentation become available. No scoring, integration or fitting performed.
