# Atlas data intake · 2026-12-12

This directory separates an external teaching and exploration dataset from AMPERES experiment records. No scientific iteration, new ranking, model training or R03 admission is implied. The current question is whether a reader can trace every plotted value back to a named source and see what information is missing.

## Quinones

Ilia Kichev, Lyuben Borislavov, Alia Tadjer and Radostina Stoyanova. [Machine Learning Prediction of the Redox Activity of Quinones](https://doi.org/10.3390/ma16206687), Materials 16 (2023), 6687. Reading level: publisher extracts, especially sections 2.1–2.3 and the data availability statement. [Source repository at the selected revision](https://github.com/carim2020/org-redox-dataset/tree/bcfffd2871d754d36913b6821587f1e62e80e623). Read the repository and geometry README files, CSV header and sample rows. The repository supplies GNU GPL v3. Preserve LICENSE and the original CSV alongside the editable extraction script and clearly mark transformed data under the same terms. No author endorsement.

Engineering intake checks established before building the display:

- Use the full filtered table at the revision above. The paper describes 494 compounds. Require 494 unique original names and finite values in every selected column. Compare every exported value with its input by ID. Fail closed on file or schema changes. No sampling or guessing missing properties.
- Pin Git blobs for LICENSE (f288702d2fa16d3cdf0035b15a9fcbc552cd88e7) and datasets/DatasetQuinonesFiltered.csv (7292cb015eb2100d80153b2ae1b058f747b41165). Verify bytes before parsing. Save locally for offline rebuilding.
- Treat deltaE_V as calculated electrode potential in the authors' molecular model. Molecule IDs are source keys, not verified PubChem identifiers. Do not equate any potential with terminal voltage. Do not infer cycling, energy density, safety, synthesizability or performance of the four research directions.
- The geometry README lists B3LYP/6-311++G(d,p). The paper describes B3LYP/6-311++G(2df,2p) for geometry optimization. Keep that discrepancy open. No recalculation or interpretation of exported XYZ geometry is implied.
- The paper describes one related series of quinones, including generated derivatives. Empty areas in a projection can reflect the authors' selection process. Avoid treating them as proof of physical impossibility, lack of prior art or discovery.

### Rebuild and audit

The original CSV and license are byte-for-byte copies. The [pinned archive](https://codeload.github.com/carim2020/org-redox-dataset/zip/bcfffd2871d754d36913b6821587f1e62e80e623) supplied the XYZ files. On 2026-12-12 AMPERES repacked their unedited ASCII contents as a dictionary keyed by relative path in `quinones/xyz.json`. The [builder](quinones/build.py) records SHA-256 checksums, selects 22 fields, parses the coordinates and generates a browser-readable version. The repacked and transformed datasets retain the repository's [GPL v3 terms](quinones/LICENSE). Keep the original data, license, attribution, modification notice and editable build script together when distributing the dataset. Outside material, including the paper, has its own terms.

From the repository root with Python 3.11 or later, no third-party packages required:

```powershell
rtk python -X utf8 atlas/data/quinones/build.py --check
rtk python -X utf8 atlas/data/quinones/build.py
```

The first command compares the generated file with a fresh in-memory build. The second regenerates it. To re-import the coordinates, download the pinned ZIP and pass its local path to `build.py --import-xyz PATH`. The importer checks the resulting text dictionary before writing anything. A changed archive with identical member contents is acceptable.

### Keys, units and gaps

- `Name` in the CSV is the primary key. Initial geometry uses the same stem. The reduced file names use a Li prefix, infix or suffix. The builder removes that token to match the key and rejects collisions. A composition check compares non-Li atoms in both states. The extra reduced-only key `10688_b3lyp` has no matching CSV row. Its source file remains in the raw dictionary.
- `68487052_b3lyp` (CSV line 31) lists 14 atoms including 6 H. The initial geometry has 10 including 2 H. Both original records remain available. Treat their association as unresolved.
- `138558_b3lyp` (CSV line 277) has −0.11 V. The paper describes a 0.3–2.8 V range in the Figure 2 discussion. The viewer preserves the file value and flags it. The two warnings target specific inconsistencies. Unflagged rows have no independent certification.
- The field definitions live in `FIELDS` in the builder. Source conventions include MW in daltons, deltaE_V in volts, dimensionless counts, fractions and shape indices, and molecular graph distances measured in bonds. The labels describe the descriptor columns. PaDEL settings, numerical uncertainty and transfer to other chemical families remain unverified. Shape indices have no performance units. Display values round to five decimal places. Exported values use the parsed precision.
- XYZ coordinates are displayed as supplied with separate centering and scaling per state. Close contacts are drawn for orientation only. The thresholds in source coordinate units are 1.23 for pairs involving H, 1.95 for remaining pairs involving S and 1.75 otherwise. Li contacts are omitted. No bond order, reaction path, atom correspondence, molecular dynamics or structural validation is inferred. The source CSV stays fixed when changing the displayed geometry.
- CSV export contains a subset of the transformed dataset in original row order. It retains source line numbers, the article DOI and the review flag. Include this data note and the license for redistribution. The exact upstream file is available [here](quinones/DatasetQuinonesFiltered.csv).

### Reading the property names

The [plain-English descriptor guide](../glossary.js) is explanatory. Compare the source field names in the CSV with the [descriptor reference](https://jrye.gitlabpages.inria.fr/chemfeat/gen_features.html) and [Kier index path definitions](https://molgen.de/download/MOLGEN-QSPR_User_Guide.pdf#page=54). These are terminology references, not verification of the original calculation parameters.

## Evidence graph

[evidence.js](evidence.js) summarizes the [review of four candidates](../../docs/CANDIDATE_EVIDENCE.md) and the [hybrid controls review](../../docs/HYBRID_PRIOR_ART.md). Paths have stable local IDs, a model description, a next question, gap keys and observations. Each gap records a unit, question and closure condition. Each observation refers to a study by key, identifies evidence type and boundary, and reports a specific limitation. Numeric observations additionally carry a metric name, unit and optional qualifier. Repeated links to Shon et al. are separate tests from the same publication.

[comparison.js](comparison.js) groups these observations under six questions for each of the four paths. Each entry describes the scope of the available evidence. A direct observation applies only to its stated conditions. For example, [Microsoft, Section 4.2](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/multibattery_sosp2015.pdf#page=8) reports a 1.6% circuit loss at 10 W using a laboratory power supply. This does not tell us the loss at 2.16 W or the lifetime of a complete device. A missing entry means this review has no matching result. Do not count filled cells to rank candidates.

The graph has two link types used for navigation. A path requires a question to be resolved, and an observation cites a source. The first is a proposed investigation, the second is a reading record. Neither link implies causality. Questions can have multiple paths and a study can support several observations. Extend this digest only after reviewing the source and its limits. Check exact claim wording and links in the underlying records.

## Archived model checks

[build_replays.py](build_replays.py) reads pinned project captures and a published project result table from the repository. It consumes no raw battery files, network resources or private data. Run `rtk python atlas/data/build_replays.py` from the repository root to regenerate [replays.js](replays.js), or add `--check` to compare bytes. The builder verifies SHA-256, forecast order for held-out cases, error signs, summary means and synthetic row coverage. File hashes refer to the current archive, so review any upstream line ending change before repinning.

| Record | Chart input | Scope |
|---|---|---|
| [I-0054](../../experiments/R03/I-0054/RESULT.md) | Three forecast rules × three cells | Retrospective first labeled 15 W reference step |
| [I-0055](../../experiments/R03/I-0055/RESULT.md) | Four rules × three cells | Sixth reference step, earlier measurements as inputs |
| [I-0056](../../experiments/R03/I-0056/RESULT.md) | Four rules × three cells | Seventh reference step. Includes failed recalibration |
| [I-0057](../../experiments/R02/I-0057/RESULT.md) | Five fractions × four assumptions | Values rounded as in the report. Verdicts from the [original capture](../../experiments/R02/I-0057/runs/primary.stdout) at normalized demand 0.41. |

Durations in seconds come from the AMPERES analyses of the [NASA randomized battery dataset](https://data.nasa.gov/dataset/randomized-battery-usage-5-high-temperature-right-skewed-random-walk). The measured target is the observed duration in the archive. All error bars show forecast minus observation. They represent individual differences, without an uncertainty estimate. A reported mean is the mean of absolute differences over RW18, RW19 and RW20. The method labels differ across iterations because the available prior observations change. No intermediate discharges are interpolated. No raw NASA dataset is redistributed. Consult [method notes](../../docs/REFERENCE_METHOD_LEADS.md) for reuse limitations and context.
