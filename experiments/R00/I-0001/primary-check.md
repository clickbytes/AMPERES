# Coordinator check of the closest electrical recovery paper

2026-12-12 UTC. Reading level: extracts of the [Europe PMC article XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13614088/fullTextXML) for [Shon et al.](https://doi.org/10.1021/acsphyschemau.6c00053), S-0020. Retrieved XML SHA-256 `74bf55420520b55c451477aec94de2a74bbc098945eb2f44923c99639ca2526f`. Two successful reads gave the same digest. The initial local text display failed with Windows cp1252. Retrying with UTF-8 recovered the text. No raw publisher content redistributed.

| Check | What the source supports | Consequence |
| --- | --- | --- |
| Fig. 2d and [related poster](C/sources.md) S-0069 | Adding the mediator after charging allows an electrical discharge at higher voltage. The poster attributes the initial stored charge to DHFL. | A previously charged mediator alone cannot explain this comparison. The material inventory still changes. |
| Fig. 3a–b, caption and associated discussion | Addition after cycle three. Authors report energy efficiency below 40% before and around 80% after addition. The caption identifies voltage efficiency and capacity for panel a. | Preserve the authors' reported energy efficiency separately from the panel labels. This check did not reconstruct energy from synchronized terminal traces. |
| Fig. 3c | The text reports combined capacity of both species. The current density changes after cycle 100 of 200. | Do not use the aggregate as a species-specific lifetime curve or a fixed-duty 200-cycle comparison. |
| Fig. 5 and kinetic discussion | Both species can be charged. The proposed route regenerates mediator. The reported apparent rate combines processes. | Require an independent inventory balance. Do not assign the apparent rate to an elementary transition. |
| Alternative mediator comparison | The higher discharge voltage of DHAQ accompanies a reported 58% pinacol utilization. | A voltage ranking alone cannot identify maximum delivered work. |

## Equation 3 transcription check

The repeat reviewer flagged a discrepancy. The coordinator independently inspected the [publisher equation image mirrored by PMC](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/214c/13614088/025752c8bcc4/pg6c00053_m006.webp) after a failed browser lookup. Its MD5 matches the XML asset identifier `025752c8bcc4dba419202e731ee936a5`. Counting labeled parent units as in the surrounding mechanism, the displayed dimer contributes two DHFL units on the left but only one appears on the right. One 27S4CFL unit on the left becomes two labeled derivatives on the right. Even before balancing protons or charge this is insufficient as a stand-alone stoichiometric column for the described transfer. It could be shorthand or a reporting error. Do not silently repair it or infer failure of the observed discharge from the notation. Require a separately justified balanced mechanism before quantitative replay.

## Scope of the challenge

The general claim that mediation can recover electrical discharge from a kinetically hindered molecular product has a direct precedent. This dimerization changes bonding and molecular count. It cannot alone settle a question restricted to switching two configurations of an individual molecule. Require evidence for any narrowing on physical grounds.

Test timing separately from composition. Compare an optimized direct route, mediator-only control, always-mediated mixture and controlled access to the same mixture. For the last two hold the complete inventory, envelope, elapsed storage time, load, charge budget and starting state of health fixed. Account for all reservoirs, pumping, control and regeneration. A switched route which loses its gain after these charges fails the proposed comparison. No numerical threshold has been selected for a future run.
