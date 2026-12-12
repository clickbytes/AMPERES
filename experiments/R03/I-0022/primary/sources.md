# I-0022 · Primary HYDRA setpoint review

Independent primary report, 2026-12-12 UTC. I previously inspected the I-0018 condition file and authored the I-0021 bounded decoder. I did not consult the repeat screen. **The original codebook confirms the shallow-cycle constant-power programme and defines the normalization. Its numerical energy denominator, the step-31 command and its termination rule remain unverified.** No A or B qualification.

## Search and access

The [ranked log](hits.csv) follows the two literal queries at [c65c7f0](../PROTOCOL.md), in order, one medium call each without date filters. Index version unknown. Both results were exhausted. The shared URL was opened once. Times below are UTC.

| Query | Start | Ranks |
| --- | --- | --- |
| `"HYDRA" "Thorbjørnsen" "0.25P" "MJ1" battery` | 11:24:34 | 1, exhausted |
| `"HYDRA" "13318553" "constant power" nominal energy Thorbjørnsen Bakdi` | 11:24:37 | 2, exhausted |

The original API and its readme are one data release. I inspected the ranked pages and one original codebook. No measurement files were requested. Prior metadata and reported sample summaries are identified separately below.

## S-0197 — Original Zenodo record

[Zenodo record API](https://zenodo.org/api/records/13318553), DOI 10.5281/zenodo.13318553. Web open inaccessible at 11:24:33. Sole direct retry at 11:24:45 succeeded, HTTP 200, 13372 bytes, SHA-256 `26589914ad6314aaa0fa50a10af2680c2c668a2013a70100754c96006e385c13`. Primary JSON metadata and non-Parquet file listing inspected. Thorbjørnsen et al., Corvus Energy and SINTEF, HYDRA grant 875527, version 1.0.0, 2024-08-19. Fields `metadata.description`, `version`, `license.id`, `creators`, `grants` and `files[].key`. CC BY 4.0. The catalogue description identifies maritime cycling without specifying the load. The non-Parquet entries are metadata.csv and readme.txt.

## S-0198 — HYDRA original codebook

[readme.txt](https://zenodo.org/api/records/13318553/files/readme.txt/content), same release and attribution as S-0197. Primary full text, 11:25:02, HTTP 200, 1680 bytes, SHA-256 `1f37003f104dc840f75ae6f93acd973493108472607507235f2af803d71d1a08`.

- In the timeseries section, Device, Unit and Channel locate the cycler channel. Test ID identifies a test within it. Step ID identifies a cycler instruction. The cycle counter resets between tests. StepTime counts seconds within a step.
- In the metadata section, `discharge_prate` denotes constant discharge power divided by nominal cell energy. `depth_of_disharge` (spelling in the codebook) denotes discharged energy divided by that same nominal basis. `upper_voltage_limit` and `charge_crate` concern shallow cycling. `cyc_step_id` lists the shallow-cycle instruction ranges. Distinct fields cover health checks and resistance checks.
- No numerical nominal energy, equation defining it from capacity and voltage, per-instruction command table, transition predicate or nominal ambient temperature was found.

## S-0199 — Lemonergy HYDRA check-up series

Q1.1 and Q2.1, [Lemonergy Data](https://lemonergy.com/data/ageing/hydra-mj1-2024/), secondary HTML extract opened 11:24:54. Original release cited as 1.0.0, standalone page edition unknown. Programme table row MJ1-028, programme description for this cell and column definitions `batch` and `cell`. Identifies one specimen at depth 0.20, upper 3.80 V, charge 0.25C and discharge 0.25P. The chart summarizes check-ups. Its capacity fields do not provide the energy used to program shallow discharges.

## S-0200 — Lemonergy open dataset catalogue

Q2.2, [Lemonergy Wiki](https://lemonergy.com/wiki/open-battery-datasets/), secondary HTML extract opened 11:24:54. HYDRA LG MJ1 section under source and licence, cells and test conditions, and chart selection. Cites the same release, retrieved by the publisher on 2026-11-11. The page distinguishes shallow constant-power cycling from the full diagnostic discharge to 2.5 V. It reports no stated test temperature. Shared provenance with S-0199 precludes counting this as independent experimental evidence.

## Field assessment

| Field | Lead type | Basis and limitation |
| --- | --- | --- |
| Specimen and test | Primary | [S-0190](../../I-0018/primary/sources.md) identifies 18650-LG-3500-MJ1-028, device 240022, unit 6, channel 4, test 2818574758. S-0198 explains why the full key matters. |
| Shallow-cycle mode | Primary | S-0198 plus S-0190 support constant-power discharge in the programme and a shallow step range 29–32 that contains 31. |
| Normalization rule | Primary | In magnitude, P_set = discharge_prate × E_nom. For E_nom in Wh the corresponding rate must be expressed per hour to yield W. S-0190 supplies 0.25. S-0198 defines the ratio without an explicit time-unit convention or numerical E_nom. |
| Numerical watt setting | Unknown | The 3.5 Ah catalogue value is charge. A nominal voltage, energy basis and conversion rule tied to this programme are missing. No inferred watt value. |
| Instruction 31 | Unknown | [I-0021 summary](../../I-0021/RESULT.md) documents two discharge plateaus. S-0198 provides no mapping from instruction 31 to a particular power command. Measured agreement cannot identify the command. |
| Depth and voltage settings | Primary | S-0190 supplies 0.20 and 3.8 V. S-0198 assigns them to normalized energy depth and upper voltage. Neither specifies a step-31 cutoff. |
| Diagnostic endpoint used as cycling cutoff | Incompatible | The 2.5 V check-up endpoint in S-0200 is a different test. The actual step-31 termination condition remains unknown. |
| Measurement boundary | Primary | Cell and cycler channel identified. No regulated-device output or conversion accounting established. |
| Ambient and uncertainty | Unknown | Neither a nominal 25 °C ambient nor matched uncertainty or independent replicates established. Two runs of one specimen are not two independent cells. |
| External corroboration | Secondary | S-0199 and S-0200 repeat one HYDRA lineage. Neither supplies missing controller instructions. |

The missing evidence is the original programme configuration defining nominal energy, rate units and the step-31 command and stopping rule for this channel and test. No raw-data access, integration, fitting or owner contact took place in this screen.
