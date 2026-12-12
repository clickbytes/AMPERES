# Atlas integration audit

12 December 2026 · Engineering assessment. No new submodule, account, API credential or hosted service is required. The browser reads the local data snapshots only. Source access at build time and permission to redistribute a snapshot are separate questions.

## Which sources could help?

These are discovery notes based on documentation and search extracts. Recheck the chosen release, attribution, scope, terms and access before importing it. No access to the following eight services is implied by opening Atlas.

| Source and reading level | Useful facts | Decision for this app |
|---|---|---|
| [Materials Project](https://docs.materialsproject.org/downloading-data/using-the-api/getting-started), documentation extract | Calculated crystal properties and stable material identifiers | Consider for an inorganic dataset. A maintainer can export selected records using a personal API key outside the web app. Review terms per collection. A crystal calculation needs phase and calculation provenance. |
| [AFLOW](https://www.aflow.org/documentation/), documentation listing | Computational materials records through the AFLOW API | Defer pending explicit reuse review and a list of compatible calculation protocols. Avoid duplicate structures already in another dataset. |
| [OQMD](https://www.oqmd.org/optimade/), API documentation extract | Structure and formation-energy records. The API documentation identifies CC BY 4.0 for data. | Good candidate for a source-attributed inorganic pilot using stable IDs. Formation energies alone cannot supply electrical work or cutoff curves. |
| [NOMAD](https://cloud.nomad-lab.eu/nomad-lab/faqs.html), FAQ extract | Raw calculations, method metadata and published records | Use to audit a specific calculation. Resolve embargo and record license before fetching files. Public metadata can coexist with restricted files. |
| [PubChem](https://pubchem.ncbi.nlm.nih.gov/docs/downloads), download guide extract | Compound identity and structures, contributor annotations | Verify a structure and charge state against a molecular identifier before linking. Contributor data can carry distinct terms. Prefixes in the quinone names alone are insufficient. |
| [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/contact/), SRD 69 notice | Thermochemical cross-checks under defined conditions | Reference only. Check Standard Reference Data redistribution terms before copying tables. Keep phase, temperature and standard state together. |
| [Battery Archive](https://batteryarchive.org/faq.html), FAQ extract | Cell time series with test-specific metadata | High priority for reference screening. Verify actual power, cutoff, specimen, license and availability for each study. Discovery alone does not close R03. |
| [Open Catalyst Project](https://opencatalystproject.org/open_catalyst_project_tos.pdf), terms extract | OC20 computational surface models. The terms identify a CC BY 4.0 license for OC20. | Revisit if a specific interface reaction limits a candidate. Do not extrapolate OC20 permissions to every dataset. |

An additional lead, [RedDB](https://doi.org/10.7910/DVN/F3QFSQ), is specifically relevant to redox molecules. The [paper](https://doi.org/10.1038/s41597-022-01832-2) points to Harvard Dataverse. A public metadata request returned HTTP 403 here. No RedDB records were imported. The open quinone dataset has a different scope.

## Pinned repositories

The nine gitlinks were checked against [submodules.lock.json](../submodules.lock.json). The [existing pinned README review](../docs/DEPENDENCIES.md) is the source for this mapping. No recursion, initialization or execution was performed. No API compatibility is claimed.

| Reference | Where the concept matters | Activation criterion |
|---|---|---|
| MATTER | Independent context and identity for molecular, cell and device observations | A versioned interchange schema and a lossless example |
| PRISM | Identifying which additional measurement separates competing models | A frozen design and a reproducible synthetic case |
| SEED-G | Typed dependencies between source, observation and conclusion | An explicit graph import contract and orphan checks |
| TRUTH | Independent controls and evidence review | A review workflow agreed by the project owner |
| ASAP | Measurement distortion | A specified instrument model and comparison data |
| MOSAIC | Integration overhead | Measured size, control power and conversion losses for the same configuration |
| FRACTALS | Transport across scales | A verified gradient that a lumped model fails to explain |
| origins-of-organization | Path dependence | A closed cycle with distinguishable alternative paths |
| research-boilerplate | Record conventions | Explicit adoption of the upstream engine |

## Adding another source

1. Name the user question and expected boundary. Decide what would count as a usable record before looking at outcomes. Follow the repository's frozen protocol process for scientific tests.
2. Keep the provider, publication, version, original path or identifier, license, checksum and changes made. Store only redistributable data. Keep credentials and temporary access URLs out of the app.
3. Validate identity, dimensions, units, sign, sampling, missing values and duplicate keys. Represent unavailable values as null. Never compare a theoretical molecular property directly with a measured device value.
4. Write a deterministic offline adapter and test it against a known record and malformed inputs. Expose both source and limits in the interface. Cross-source joins require an explicit identity rule and comparable conditions.
5. Keep generated views reproducible. Require an independent review and matched evidence for an accepted research stage.
