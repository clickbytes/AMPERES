# I-0012 · Independent M1B lineage screen

**No A or B. A raw-data lead exists, but calibration eligibility is unknown.**
The repository names the model and sampling rate. A secondary manifest
identifies two candidate specimens and raw file paths. Neither their sample
rows nor a qualifying ambient condition were verified. The M1-A decision
and R03 block remain unchanged.

## Access log

I followed [17a8fcd](../PROTOCOL.md) without seeing primary findings. I had
previously screened M1-A in I-0004 and encountered M1B as a different model.
All times are 2026-12-12 UTC request starts. No searches. Successful reads
were indexed extracts. No original file bytes were obtained to hash.

| UTC | ID and locator | Access and reading level |
|---|---|---|
| 11:00:48 | Y1 [Lemonergy](https://lemonergy.com/data/ageing/uconn-reil-2025/), dataset metadata, Every cell, programme descriptions, CSV columns, quality notes and attribution | Secondary extract, listed retrieval 2026-11-11, battery-data revision 2e213cf |
| 11:00:48 | Y2 [Manufacturer sheet mirror](https://a123batteries.com/product_images/uploaded_images/APR18650M1B.pdf) | Unread. Web open inaccessible and retry at 11:00:54 inaccessible. Direct HTTPS twice from 11:01:13 returned 404. |
| 11:00:54 | Y3 [UConn REIL Datasets 1](https://digitalcommons.lib.uconn.edu/reil_datasets/1/), Y1 Original dataset link, description, terms, citation and downloads | Primary landing extract. Nowacki et al., associated article February 2025, DOI 10.1016/j.jpowsour.2024.235813. Dataset edition unknown. |
| 11:00:54 | Y4 [Lemonergy manifest](https://lemonergy.com/data/ageing/uconn-reil-2025/manifest.json), Y1 Manifest link, schema_version 1, cells, batches, other_files and source_files first two entries | Secondary JSON extract. One lineage with Y1 and Y3. |
| 11:01:02 | Y5 [README.txt](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=0&type=additional), Y3 file list | Unread. Web inaccessible twice including retry at 11:01:13, then direct HTTPS 403 twice. |
| 11:01:02 | Y6 [CyclingParameters.csv](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=2&type=additional), Y3 file list | Unread. Same retry and access failures as Y5. |

## File and specimen selection

Y3 lists README, rpt_data.zip, cycling_part1.zip, cycling_part2.zip,
CyclingParameters.csv, CITATION.bib and LICENSE.txt. I inspected the
listing and Y4 condition metadata first. Y4 reports 11 conditions with
C-rate discharge and Y1 reports reference discharges near 0.40 A to 2.0 V.
None identifies a constant-power setpoint or confirms nominal 25 °C.
There is **no verifiably qualifying condition** for run selection. For
lineage checks only, the first lexical condition is Group 1 with six cells,
2C CC-CV charge, 1.5C discharge and 60% depth of discharge. Its first two
specimens have these first named parts in Y4.

| Specimen | cycling_part1.zip member | rpt_data.zip member |
|---|---|---|
| cell_02 | `cycling_cell_02_part00.csv` | `rpt_data/rpt_cell_02_part0.csv` |
| cell_03 | `cycling_cell_03_part00.csv` | `rpt_data/rpt_cell_03_part0.csv` |

Y4 lists member sizes and CRC-32 plus parent archive hashes. These are
publisher-reported metadata. The archive members have no standalone run
links in Y3. Y5 and Y6 exhausted the two follow-up links for that release.
No archive was downloaded. All raw members, including those above, remain
uninspected. Their headers, exact runs and first and last samples are
unknown. Y1's derived cycle summaries cannot substitute for them. The
other members, citation and licence files were outside this link budget.

## Evidence matrix

| Item | Judgment |
|---|---|
| Identity and envelope | Y3 reports 64 LithiumWerks APR18650M1B cells. Y4 reports 1.2 Ah and LFP/graphite. Lot, edition and same-revision maximum diameter and height unknown. No M1-A transfer. |
| Service and boundary | Cell-level cycling and constant-current pulses reported. C-rate and reference capacity summaries are incompatible with demonstrating 2.16 W or any measured fixed-power trajectory. Regulated output, losses and complete geometry unknown. |
| Time and channels | Y3 reports 1 Hz. Y1 reports Time (s) restarting per protocol and reference test. Summary voltage extrema (V), charge (Ah) and duration (s) cannot establish synchronized raw t/V/I or t/P. Raw units and signs unverified. |
| Temperature and cutoff | Nominal ambient unknown. Y1 reports missing cell temperature and a reference discharge endpoint at 2.0 V. Actual endpoint and cycling cutoff per specimen unknown. |
| Conditioning and health | Y3 describes reference tests about every 3.5 days and 80% remaining capacity as end of life. Group parameters and periodic checks do not determine exact initial health or rest history for a selected run. |
| Replication and uncertainty | Distinct specimen identifiers and group membership supported by Y4. No matched replicate trajectories, instrument uncertainties or timing errors verified. |
| Reuse | Y3 Terms of Use lists CC BY 4.0, consistent with Y1 and Y4. Attribution to Nowacki et al. required. Y2 rights unknown. |

No measured scores, fits or raw data are included.
