# R03 · I-0004 · Frozen reference eligibility and arithmetic screen

2026-12-12 UTC. Parent 8947254a047195c65ecf535ae7d269269130ea39. Q-0006, T-0004. A prerequisite to measured reconstruction. This screen alone cannot accept R03. No hardware work or material ranking.

## Inputs, prediction and scope

Fixed Git blobs at the parent. data/reference.json 1ed37cc2a484f83d0184157bdc0c5690701b4b0b, docs/BENCHMARK.md d382bd5d4d183f8e7c6cfc4773c0a26e360455be, docs/DATA_MODEL.md 9285c70448b5dc67861b2d22f861bd445da8aa9b and docs/PHYSICS.md 401643b3dc3094a9a4e22f3a31ece5982fe86cd4. Candidate labels are scoped to this screen only. Choose Molicel P30B as anchor, Panasonic/Sanyo NCR18650GA as a high-energy candidate and A123 APR18650M1-A as a different-chemistry comparator candidate. Verify product identities and dimensions. Do not silently substitute variants.

Prediction: at least one lacks an accessible compatible trace. H0 all three meet the common service and evidence conditions, H1 at least one fails compatibility, H2 missing access or metadata prevents adjudicating a channel. These are findings about screened evidence, never claims of nonexistence.

## Search

One separate reviewer per candidate. Use web.run search_query, one literal q per medium call, no recency filter. Screen first five URLs per query or all if fewer. Record query, UTC, rank, title, URL, disposition, grouped source ID and exact inspected locators. Retry failures once. Direct lookups of links from a hit may resolve sources, with URL, publisher, reading level, date/version, reuse status and SHA-256 if bytes retrieved. Log failures, duplicates and variants. Metadata only, no redistribution. No additional queries. No seed. Dynamic index version unavailable.

| Candidate | First query | Second query | Reserved IDs |
| --- | --- | --- | --- |
| REF-01 | Molicel INR-18650-P30B manufacturer datasheet discharge curves | Molicel P30B 18650 constant power discharge test raw data CSV Wh | S-0091 through S-0105 |
| REF-02 | Panasonic Sanyo NCR18650GA datasheet discharge curves | NCR18650GA constant power discharge raw data CSV Wh 18650 | S-0106 through S-0120 |
| REF-03 | A123 APR18650M1-A datasheet discharge curves | APR18650M1-A constant power discharge raw data CSV Wh | S-0121 through S-0135 |

## Inclusion and controls

For each candidate require identity, maximum envelope no larger than 18.6 mm diameter and 65.2 mm length, an accessible measured time series at 2.16 W constant power at common electrical terminals and nominal 25 °C, V and I versus time or power and time yielding Wh to a documented compatible cutoff, conditioning and state of health, uncertainty or replicates and permission for computational reuse. Accept a reported 2.16 W setpoint, not an interpolation of constant-current curves. Separate cell and regulated boundaries. Label each item supported, incompatible or unknown with the evidence. A contradictory document cannot exclude another dataset. No integration of measured curves in this iteration. Any missing mandatory item blocks a qualified set. Independently review identity and eligibility before naming controls.

The coordinator checks the nominal arithmetic independently with decimal SI conversion and floating-point direct-unit formulas. Compute only cylinder cm³, Wh from Ah and V, nominal Wh/L, idealized paired-electrode Wh/kg and all nominal index targets in the pinned files. Compare independent paths within relative 1e-12 and printed values within half their final displayed unit. Require matched delivered Wh still null. Use Python standard library, CPU, no seeds. Seal script SHA-256 before running `python arithmetic.py` in this directory. Save command, environment, stdout, stderr, status and repeat for byte equality. Preserve failures and do not adjust thresholds. A numerical discrepancy blocks the relevant control. Require independent review. Future measured validation needs a separate freeze including uncertainty thresholds and held-out traces.
