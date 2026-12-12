# 24-hour rest data · intake contract

2026-12-12 · Source visualization only. No scientific fit, material ranking, experiment or R03 admission. The question is whether users can inspect how a measured voltage changes after a load or charger is disconnected.

**Attribution.** Iulian-Teodor Voicila, Bogdan-Adrian Enache, Irina Vilciu and George-Calin Seritan, National University of Science and Technology POLITEHNICA Bucharest. [24-hour raw OCV relaxation dataset for rechargeable batteries with different chemistries](https://doi.org/10.21227/651q-8v82), IEEE DataPort v1 (2026). [Related publication by Voicila et al.](https://www.mdpi.com/2313-0105/11/5/186), Batteries 11 (2025), 186. [GitHub mirror](https://github.com/BulyK47/battery-datasets/tree/ec8f3f3bc0898bb440432cb11a434250d6bcbb0c/ocv-relaxation-24h) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Reading level at intake: repository metadata, dataset README extracts and license. No independent check against IEEE DataPort, published article methods or original laboratory files.

Engineering checks specified before reading the CSV values:

- Only the 16 CSVs under ocv-relaxation-24h/csv at the revision above. Preserve input bytes and provider license. Pin individual hashes and verify the source path, cell identifier, units, target state of charge and direction. Preserve reported labels even where a rating looks unusual.
- Expect eight cells, 30 distinct voltage series with 1,441 readings each, timestamps spanning 0–24 hours at one-minute intervals. Histories from the same cell share a specimen. Require finite values and no missing or duplicate trace IDs. Reject mismatches for review. Do not fill missing times or infer voltages.
- The display may use minutes as the index after verifying the timestamps. Plot original voltages and optionally show change from the first point in mV. Do not estimate any electrical work from open-circuit voltage alone. The target state of charge is a reported conditioning label. Different targets and different histories need explicit labels. Do not pool unrelated cells.
- Report source conditions of 23 ± 2 °C ambient and 65 ± 20% RH. The external service is disconnected. These traces cannot be used as evidence for 2.16 W delivery.

## What was imported

On 2026-12-12 the 16 CSVs and [LICENSE](LICENSE) were copied unchanged from the pinned mirror, verified against the Git tree blob hashes and recorded in [sha256.json](sha256.json). A [local builder](build.py) parses original decimal readings into arrays, groups the series by source cell and history, and replaces the common hour column with minute indexes after checking every timestamp within 0.000001 minute. It also transcribes selected specimen fields from the source README. The index and arrays constitute a modified display copy. Run `rtk python atlas/data/rest/build.py --check` to verify it offline or omit `--check` to rebuild curves.js.

All 30 series and 43,230 voltage samples passed these input checks. Each history has its own file. The same column ID in two files can mean different conditioning. Always retain both filename and column. The viewer renders all samples within the window, with straight visual connections and no fitting. Cursor values are recorded samples at whole minutes. Changes shown in mV are 1,000 times the voltage difference from minute zero.

The six chemistries are the source's labels. The battery format and nominal capacities are metadata from the provider. They have not been independently checked against manufacturer specifications. No matching of these cells to NASA, LG M50T, P30B or other Atlas records has been inferred.
