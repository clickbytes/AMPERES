# I-0018 · Primary HYDRA-MJ1 lineage screen

Independent primary reviewer, 2026-12-12 UTC. I suggested the lead from I-0004 S-0129 before the [freeze](../PROTOCOL.md). I did not consult the repeat lane. The [access log](hits.csv) records the anchor, two links from it and two files of the original release. One retry across methods for the Zenodo landing page. No wider search.

**File-level method lead, no verified A or B.** The original condition record and a directly retrieved Parquet footer identify a specimen with a power-rate setting and timestamped electrical fields. The footer does not establish a continuous constant-power run, its setpoint in watts or endpoints. Calibration eligibility at nominal 25 °C also remains unknown. Keep this alternative separate from M1-A and the existing anchor.

## S-0187 — Lemonergy HYDRA check-ups

[Secondary HTML extract](https://lemonergy.com/data/ageing/hydra-mj1-2024/), battery-data revision 2e213cf, source retrieval dated 2026-11-11. Introduction, programme table, column definitions for batch and cell, quality notes and attribution. The site describes 32 LG INR18650-MJ1 cells under 26 programmes. Its check-up series summarizes capacity observations, distinct from shallow cycling. The check-up discharges include current-controlled and CC-CV profiles. The programme label P represents power relative to nominal energy. The site reports an empty temperature column and warns of spreadsheet formatting in step ranges. No raw-data hashes computed from this web extract.

## S-0188 — HYDRA original release

[Zenodo record 13318553](https://zenodo.org/records/13318553), DOI 10.5281/zenodo.13318553. The first web open failed. The sole direct retry yielded a 188809-byte HTML response, SHA-256 `4ed661ba8baf6fd44fc7dac77467a8a2b5eb9d0f3d6ebdb88ee6635db49fc359`. Inspected the description metadata and file hrefs, including INR18650_MJ1_12.parquet. The maritime application description alone does not define the load. Release and rights details below are credited to the secondary manifest. I did not independently verify licence text from the original HTML.

## S-0189 — Check-up manifest

[Secondary JSON extract](https://lemonergy.com/data/ageing/hydra-mj1-2024/manifest.json), schema 1. Citation, licence evidence, cells, batches and source_files entry for MJ1-028. Thorbjørnsen, Bakdi, Kandepu, Mousteau and Clark, Corvus Energy and SINTEF, HYDRA, Zenodo 1.0.0 (2024). The manifest reports CC BY 4.0 for the original release. Its batch descriptions identify shallow CC-CV charging and constant-power discharge to specified depth, with separate periodic check-ups.

Using the published batch labels, the first lexicographic condition is DOD 0.20, upper 3.80 V, charge 0.25C, discharge 0.25P. Its sole listed specimen is MJ1-028. Test ID 2818574758 also occurs for other specimens, so the file and specimen are essential. I inspected this candidate provisionally to test method eligibility. No second specimen is listed for this batch.

## S-0190 — Zenodo condition file

[metadata.csv](https://zenodo.org/records/13318553/files/metadata.csv?download=1), original record file named by S-0187 and S-0189 and addressed using the release's file URL pattern. Direct retrieval 6246 bytes, SHA-256 `25a87b2d9ac8f5504e930df89b238c82a4217437da6bd91a38f3a9573da07d38`. Inspected header and row keyed by 18650-LG-3500-MJ1-028. Device 240022, unit 6, channel 4, test 2818574758. Start 2021-01-18 08:24:21 UTC, end field blank. The four settings agree with the selected batch. The cycling step range is 29–32. The health and resistance step fields appear as dates, so no operational sequence is inferred. The recorded spacing of 500 equivalent full cycles does not determine health at a particular discharge.

## S-0191 — Zenodo specimen file

[INR18650_MJ1_12.parquet](https://zenodo.org/records/13318553/files/INR18650_MJ1_12.parquet?download=1). Direct suffix range response, HTTP 206, bytes 2953470777–2953732920 inclusive of 2953732921. SHA-256 **of the 262144-byte suffix only** `c893ebaaf6e81c17311730260853e6f556bd8711b942d07811c727b2b4b96f68`. I inspected printable field names and metadata in the terminal Parquet footer, including its PAR1 marker. No full-file hash computed. The full size agrees with S-0189.

Fields include test and step identifiers, datetime, step time in seconds, current in A, voltage in V, power in W, capacity in Ah, energy in Wh and temperature in °C. These names do not verify populated samples, clock spacing, polarity, synchronization, temperature or control accuracy. No decoded run header, first loaded sample or last sample was obtained. Both release links were used. No additional ranges, other specimens or entire multi-gigabyte file were fetched.

## Eligibility limits

| Requirement | Finding within this lineage |
| --- | --- |
| Identity and maximum dimensions | Model supported, manufacturer revision and both dimensional maxima unknown. |
| Load and boundary | Cell-level cycling lead. Setpoint recorded as 0.25P. No verified numeric watt setpoint, 2.16 W delivery or regulated-output evidence. |
| Ambient and preparation | Nominal ambient unknown. Upper voltage and charge rate reported, matched conditioning, rest and health unverified. |
| Clock and samples | Datetime and electrical schema supported. Sample rows, run bounds and continuity unknown. |
| Cutoff | Partial depth target reported. No confirmed terminal cutoff or complete service trace. |
| Uncertainty and repeats | One listed specimen for this condition. No verified instrument uncertainty or independent matched replicate. |
| Rights | CC BY 4.0 reported by S-0189. Original licence confirmation outstanding. |

No measured work computed. Further review would need the power normalization, condition-specific run boundaries, sample-level inspection, temperature provenance and verified reuse terms.
