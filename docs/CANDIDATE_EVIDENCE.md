# Four storage candidates in plain English

[Updated research decisions](ATLAS_RESEARCH_REVIEW.md) · [Trial register](../sources/S-0222.md)

12 December 2026 · Research notes · 3/12 stages accepted · [Candidate decisions](CANDIDATE_REVIEW.md) · [Test requirements](BENCHMARK.md)

**Which one keeps a device running longest?** We cannot tell yet. The fair test is a constant 2.16 W at nominally 25°C in the same external space, with the same cutoff rules. Each additional hour means 2.16 Wh delivered to the load. Count the space and energy used by supporting hardware.

| Candidate | What has been demonstrated | Main risk | Decision |
|---|---|---|---|
| Hybrid battery | Different batteries can share power under software control. | A steady load may leave little for the high-power module to do. Electronics displace cells. | Compare the best single type, passive sharing, a preset schedule and an ideal controller. Bound the upside before training. |
| DHFL with 27S4CFL | A mediator raised discharge voltage in a working aqueous flow cell. | The mediator stores charge too. Tanks, pumping and reset can consume the benefit. | First chemistry to investigate. Reconstruct energy and material flows for matched trials. |
| Gosset molecular reservoir | A molecular bond can take up and release an electron pair. | Different charging and release potentials can cost energy. | Use as a mechanism test until full-cell work and retention are available. |
| Norbornadiene (NBD) and quadricyclane (QC) | Light changes the molecule. An electrode can trigger its return. | Heat and electrical output are different products. Light is an energy input. | Keep as a solar comparison. Require sustained electrical output after illumination ends. |

## What the sources establish

| Candidate and source | Evidence inspected | Result | Limit for AMPERES |
|---|---|---|---|
| Hybrid · [Microsoft, 2015](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/multibattery_sosp2015.pdf) | Paper extract, prototype and simulation study | Up to 22% more effective capacity in a detachable-keyboard example by avoiding battery-to-battery charging losses. | The comparison starts with a lossy charging path. A well-designed single pack may avoid it too. |
| Hybrid · [Molicel P30B](https://www.molicel.com/inr-18650-p30b/) | Manufacturer specifications | 3.6 V nominal, 3.0 Ah typical, 10.8 Wh. | Dividing by 2.16 W gives five hours on paper. The actual cutoff time needs a matched trace. P30B is a control. No partner cell selected. |
| Hybrid · [Joint sizing and dispatch, 2024](https://arxiv.org/abs/2408.16507) | Preprint abstract, model | NCA–NMC minimized consumption in the modeled vehicle case, accounting for weight and efficiency. | A driving cycle includes demands absent from constant power. |
| Hybrid · [Predictive control, 2025](https://www.mdpi.com/1996-1073/18/20/5462) | Paper extracts | The controller includes converter losses and estimates state of charge. | Measure conversion efficiency at our load before transferring the approach. |
| Hybrid · [Q-learning, 2026](https://link.springer.com/article/10.1007/s42452-026-09755-y) | Abstract, simulation | Three controllers across 243 runs supplied the same required 730 Wh. Q-learning improved balance. | A fixed energy request leaves maximum runtime untested. |
| DHFL · [Earlier fluorenone chemistry, 2021](https://pubmed.ncbi.nlm.nih.gov/34016776/) | Abstract | Aqueous flow batteries used reversible ketone hydrogenation and dehydrogenation. | Related chemical family with a different reaction. Keep its cycling data separate. |
| DHFL · [Shon et al., 2026](https://www.pnnl.gov/publications/redox-mediated-reversible-c-c-bond-cleavage-aqueous-electrochemical-systems) | Author institution abstract and [figure review](../experiments/R00/I-0001/primary-check.md) | Adding 27S4CFL after charging raised discharge voltage by about 0.7 V to about 1.1 V. Spectroscopy supports dimer formation and cleavage. | Adding material changes the inventory. This test alone leaves reset energy unknown. |
| DHFL · [Same study, mixed cycling](https://doi.org/10.1021/acsphyschemau.6c00053) | Fig. 3 discussion | Authors report energy efficiency rising from below 40% to about 80%. Combined capacity showed no significant fade over 200 cycles. | Both species contribute. Current density changed after cycle 100. Separate voltage efficiency, energy efficiency and capacity. Temperature varied during cycling. |
| DHFL · [Supplement](../sources/S-0222.md) | Tables S1–2 and Figs. S9–12 | The two S11b–c liquid inventories alone require 45 mL. S10 uses another mediator. | That high-rate setup exceeds the 17.72 mL envelope. Timing and utilization cannot be transferred between different mediators. |
| Solar · [Wang et al., 2022](../sources/S-0223.md) | Fig. 5C and article pp. 8–9 | Voltage reached 0.18 mV on a thermoelectric chip. Peak power of about 0.1 nW was estimated. | Separate S3 conversion path. No net load balance established here. |
| Molecular · [Gosset et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32101420/) | Abstract, electrochemical observations and molecular interpretation | Two pyridinium groups on a naphthalene framework form a bond on two-electron reduction. Electrochemical cleavage returns the pair. Compound 2 exhibited hysteresis and chemical reversibility. | Two electrons per molecule do not determine Wh per device. Need both electrode reactions, active concentration, voltage under load, recovery and cycling data. |
| Solar · [Brummel et al., 2016](https://doi.org/10.1002/cssc.201600127) | Abstract and [archived manuscript extracts](../experiments/R00/I-0001/A/sources.md) | Electrochemical and spectroscopic characterization. Authors proposed electrode coupling for electrical recovery. | The measured redox separation captures less energy per electron than the neutral isomer energy difference. Terminal Wh remain unverified. |
| Solar · [Waidhas et al., 2020](https://cris.fau.de/publications/242211178/) | Abstract, cycling measurements | A substituted NBD/QC pair on graphite showed over 99.8% reversibility in a study with 1,000 cycles. | This measures molecular conversion. It gives neither electrical efficiency nor remaining battery capacity after 1,000 cycles. |
| Solar · [Surface science review, 2024](https://pubmed.ncbi.nlm.nih.gov/38375756/) and [FAU research overview](https://www.fau.eu/2024/04/news/research/molecule-as-supplier-and-energy-storage-solution-for-solar-energy/) | Review abstract and institutional account | Researchers are studying interfaces and the dynamics of converting light to stored energy. | The electrical device remains a research goal in these sources. |

## Prior art and duplication

| Branch | Patent evidence | Implication |
|---|---|---|
| Hybrid | [US11495982B2](https://patents.google.com/patent/US11495982B2/en#claims), claim 1 extract, aircraft propulsion. [Other controls](HYBRID_PRIOR_ART.md). | The broad energy and power split is established. Investigate the value of measurements when power limits depend on remaining energy. |
| DHFL | [US20210147347A1](https://patents.google.com/patent/US20210147347A1/en#claims), selected claims 1, 4, 14 and 17 on compositions and flow systems. | Related chemistry. Coverage of this exact mediator and timing remains unresolved. |
| Gosset | Targeted patent search using Gosset, superelectrophore, pyridinium and electron storage yielded no verified exact match. | The 2020 publication itself establishes prior work. Search by chemical structure and patent family before drawing patent conclusions. |
| NBD/QC | [US4582578A](https://patents.google.com/patent/US4582578A/en), title and record on electrochemical QC conversion to NBD. | The switching idea has a long history. Require a measured energy balance for electricity production. |

## How to decide what to fund next

1. Obtain matched P30B, high-energy and alternative traces. [Reference data gaps](REFERENCE_EVIDENCE_HANDOFF.md). Keep [15 W NASA tests](REFERENCE_METHOD_LEADS.md) separate.
2. Compare the best feasible common schedule with the upper bound from perfect information. Stop pursuing adaptive control if even that gain cannot cover measurement and control costs. [Reasoning](HYBRID_PRIOR_ART.md).
3. For DHFL compare no mediator, mediator only, continuous mediation and timed mediation. Match the inventories of the last two arms. Integrate terminal power through cutoff and subtract external reset and auxiliary inputs once.
4. Reopen the other molecular branches for device ranking when closed-cycle measurements identify input energy, electrical output, losses and restoration of the starting materials.

Scope covers the four named candidates and close comparators. Searches combined names and chemical abbreviations with electron storage, redox mediation, discharge, direct electricity, reversibility, power sharing, predictive control and reinforcement learning. Sources include publisher records, PubMed, laboratory records, manufacturer data, Google Patents and the project archive. Rows on the same paper share evidence. This targeted review cannot establish exhaustive coverage, patent clearance or an independently reproduced device advantage.
