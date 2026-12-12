# R01 · I-0002 · Frozen pilot for Q-0002

2026-12-12 UTC. Parent a9e9c59ca6e9ab56d350a0547ea6cbba4b603bbb. Scope is representation and deterministic synthetic accounting only. No material ranking, calibrated simulation, mechanism validation or experiment. The [R00 decision](../../../decisions/D-0003.md) motivates the comparison.

## Prediction

Two histories can have identical measured electrical input, output, heat and configuration occupancy per phase while the internal source of the output differs. H0 for this finite pilot is that the observation alone uniquely determines the source in the admitted examples. H1 is that the projection is ambiguous and a complete internal ledger separates the specified histories. H2 is that the representation fails or essential entries are missing. Explicit internal flow is a synthetic witness assumption. It cannot be inferred merely by including a field in a schema.

## Fixed inputs

Git blobs at the parent, read at recorded levels. No new retrieval. Four families only.

| Input | Blob SHA-1 |
| --- | --- |
| sources/S-0001.md · conventional cell | 061632742101021b147058fdbec8e783d03abd05 |
| sources/S-0005.md · mechanical coupling | 152c09d0cd9ce36c3e0407be4aafed28b6448508 |
| experiments/R00/I-0001/A/sources.md · S-0020 mediated and S-0033 photo-thermal | 675029fb39b144aec6bb3e7ae2eb40a418ad6e43 |
| docs/PHYSICS.md | 401643b3dc3094a9a4e22f3a31ece5982fe86cd4 |
| docs/DATA_MODEL.md | 9285c70448b5dc67861b2d22f861bd445da8aa9b |
| docs/BENCHMARK.md | d382bd5d4d183f8e7c6cfc4773c0a26e360455be |

A separate fixture author writes fixtures.json and expected.json before running any checker. Commit fixtures, reference labels and atlas under their own input revision and record SHA-256 values before execution. No checker author may consult those files before submitting their implementation. Input authors must not inspect implementation. The coordinator compares results after sealing both. Reviewers record roles and any leaks. No randomness, training or seed.

## Input contract

- atlas.json is an object with schema "amperes-atlas/1" and examples list. Each example has id, family (li_ion, mechanical, mediated, photo_thermal), source_id, reading_level, conditions, units, states, transitions, reservoirs, ports and unknowns. Each list must be nonempty. Transitions link declared state IDs via from and to. Include source locator, counter-reaction status, signed port direction, storage or reset gaps, scale and use limitations. Unknown fields remain null with reasons. Examples can be incomplete literature abstractions. They never enter synthetic metrics.
- fixtures.json is a list of objects with id, initial, steps. Initial is a dictionary of nonnegative integer token counts A, B (configuration), M, N (mediator), R, S (counter), G, H (gate), all eight keys required. Each pair is conserved. Zero is explicit. Internal energy stocks config and mediator start at zero J.
- Each ordered step contains phase (charge, hold, discharge, reset in this exact order once each), consume and produce dictionaries of nonnegative token counts (omitted keys mean no change), and flows. Each flow is [source, sink, positive integer joules]. Allowed nodes are config, mediator, terminal, heat, light, mechanical. A flow connects distinct endpoints, at least one internal. Terminal, heat, light and mechanical are external. Transfers execute in list order. A null flows entry for a whole step represents missing information. Empty list means known no transfer.
- All reactants must be available before a step. Require each token pair total unchanged after every step. No internal stock can go negative even temporarily. Check exact final inventory and energy restoration. These two ledgers are intentionally abstract. No molecular charge, token-to-energy equation of state or feasibility follows from closure.
- Observation is a list per phase of [phase, B after step, terminal input J, terminal output J, heat output J]. Include no internal flow tags. Attribution is the set of immediate internal sources delivering to terminal during discharge. Use sorted labels joined with +, or none. It denotes the last reservoir only. Return unknown attribution for all nonclosed or missing cases. Exogenous light, heat or mechanical input puts a closed record in the external class. A heat sink alone does not.
- expected.json is an object keyed by id. Each value has status (invalid, unknown, open, external or closed), attribution (config, mediator, config+mediator, none or unknown) and observation (the projected list for closed and external, null otherwise). Precedence on single-fault cases is malformed schema, token or stock violation → invalid, missing flows → unknown, nonrestoration → open, exogenous closed → external, else closed. Avoid mixed-fault cases. The observation-only comparator pools all closed witnesses with identical projection and returns unknown when labels differ.

## Inclusion and acceptance

Include every supplied case, at least twelve unique identifiers. Require an indistinguishable closed pair with unlike sources, a heat-only example, explicit external input, missing flow, missing counter reset, missing gate reset, impossible reactant prefix, energy overdraft, broken parent balance, a valid split and a known zero-flow control. The author supplies the hand-derived expected values independently. No rounding tolerance on integer J or token counts. All four source examples must have traceable declared units, states, transitions, reservoirs, external ports and unknowns. Require 100% label and projection match and abstention on the ambiguous pair, no excluded failures, independent review and complete capture. Any failed condition blocks acceptance for this iteration. Preserve negative results and freeze a new iteration for changes.

## Execution

From this directory, Python 3 standard library on CPU. Run `python check.py` exactly once for the first capture, preserving stdout, stderr, status, environment, code and input digests. Retain the report for every case including failures. Repeat from the same revision to check deterministic output. Failures to distinguish projection, hidden stock borrowing, false closure and zero imputation are failure modes. R02 must separately address actual physics and dimensional checks. No credit toward R03 or R04.
