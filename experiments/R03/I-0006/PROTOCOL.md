# R03 · I-0006 · Frozen repository-first evidence screen

2026-12-12 UTC. Parent 6e8d578. Q-0006 and T-0004. Inherit eligibility, units and exclusions from [I-0004](../I-0004/PROTOCOL.md). Prior searches emphasized candidate names; this screen adds indexed dataset repositories and raw trajectory terms. Screen REF-01 P30B, candidate REF-02 M35A and candidate REF-03 APR18650M1-A. Other single 18650 cells may be method leads.

Predict zero A and at least one B. Competing outcomes are at least one A or no A/B. A requires every inherited field including measured 2.16 W at nominal 25 °C and verified maxima. B requires accessible reusable measured constant-power data, explicit setpoint, model and sample identity, time and terminal voltage/current or power with units. B is a method lead only. C means documented incompatibility. U means unresolved metadata or access. Preserve fields independently if any remain unknown. Qualification requires independent agreement supported by source locators. A alone cannot close R03.

Primary and repeat each issue one literal web.run search_query per line with medium response and no date filter. Screen first five URLs or exhaustion. Index version unknown. No seed.

- `"18650" "constant power" discharge dataset site:zenodo.org`
- `"18650" "constant power" discharge dataset site:data.mendeley.com`
- `"P30B" "constant power" discharge raw dataset 18650 -site:molicel.com`
- `"18650" "2.16 W" discharge voltage current time dataset`

Inspect ranked URLs and up to two first relevant direct dataset/file links per distinct record. One retry on error. Keep `hits.csv` (query, utc, rank, title, url, disposition, source_id) and `sources.md` in each role directory. Reserve S-0146 through S-0165 for primary and local Y labels for repeat. Record release version, sample/run identity, reading level, exact fields and locators, license and SHA-256 if bytes retrieved. Compare header and endpoint records where accessible under the limits. Deduplicate original datasets. Preserve access failures. No raw-data redistribution, integration, fitting, hardware work or additional searches. Review reports only after both are submitted.
