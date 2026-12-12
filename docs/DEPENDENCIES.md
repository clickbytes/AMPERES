# Dependency contracts and cross-project reuse

AMPERES owns energy storage cycles, device evaluation, manufacturing and safety gates. It does not own general relational representation, fundamental physics, astronomy or common research tooling. Existing projects are references at pinned commits, not proof of electrochemical findings. No changes to sibling projects.

| Repository | Pin | Intended reuse and limitation | First stage |
|---|---|---|---|
| [research-boilerplate](https://github.com/clickbytes/research-boilerplate/tree/6a4b5c47813bae2562486289996d2f348b4a77fe) | `6a4b5c47813b` | record discipline; reference only | R00 |
| [PRISM](https://github.com/clickbytes/PRISM/tree/0e1f9429df6359a77e59238c7598cd3512f067af) | `0e1f9429df63` | identifiability and experiment design; synthetic evidence only | R02 |
| [SEED-G](https://github.com/clickbytes/SEED-G/tree/c0584e7f0e127f667127c2bdbb1712d8582d86e6) | `c0584e7f0e12` | typed dependencies and independent inputs; draft | R02 |
| [FRACTALS](https://github.com/clickbytes/FRACTALS/tree/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293) | `f59bb59a7b71` | conservation-aware scale interfaces; specification, not validated solver | R07 |
| [MATTER](https://github.com/clickbytes/MATTER/tree/4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7) | `4c7fbd0b5ddc` | context and source lineage; no electrochemical solver | R01 |
| [origins-of-organization](https://github.com/clickbytes/origins-of-organization/tree/d70736dcb35847bbc6f27a1c825be9a5d55b1ef1) | `d70736dcb358` | transport and path dependence concepts; conditional reuse | R07 |
| [TRUTH](https://github.com/clickbytes/TRUTH/tree/fd136de73c56f5c652c0d8c9f3189bf4a91003b5) | `fd136de73c56` | measurement and independent controls; not battery validation | R10 |
| [ASAP](https://github.com/clickbytes/ASAP/tree/6d6c13436f10b9c886d2e9b2012d045adb5c9be1) | `6d6c13436f10` | measurement distortion and observation model | R10 |
| [MOSAIC](https://github.com/clickbytes/MOSAIC/tree/f60a9ca472b1fc8933517e81327eaaad5b92ad79) | `f60a9ca472b1` | partition and integration tradeoff methodology; synthetic hardware pilot | R08 |

NICEIL/BABE: nuclear landscapes and conservation ideas are contextual only; no nuclear reaction or new fundamental law is required. NOVA: optional performance backend after profiling; no presumed speedup. These are links only, not runtime requirements. External solver/data candidates: Materials Project, OQMD, PyBaMM, Quantum ESPRESSO, ASE, LAMMPS, Argonne BatPaC, USGS, IEA. Record license, version, input digest and validation before use.

Direct submodules are optional references; initialize selectively (e.g. `git submodule update --init --depth 1 -- related/research-boilerplate related/PRISM`). Never use recursive checkout because upstream projects may refer to each other. Read upstream licenses and AGENTS before copying; do not transplant sample claims or releases. No required build dependency at bootstrap. The adapted Markdown records use the research-boilerplate philosophy; they are not advertised as compatible with its validator. If integrating the upstream engine later, migrate in a separate reviewed step and reproduce its checks. Dependency updates require reason, revision, changed interface, evidence impact and license review.
