# How much is it worth knowing what each module has left?

12 December 2026 · Preliminary review at 694a3e2 · 3/12 accepted. R03 still needs measurements. [I-0058](../experiments/R02/I-0058/PROTOCOL.md) remains a draft.

**Think of two water tanks.** One holds more water but has a narrower outlet. If both tanks start at their lowest possible levels, a gauge can tell you that, but it cannot increase the flow. First calculate what a fixed plan can guarantee. Then check whether live readings could ever justify their cost.

## What already exists

| Source and reading level | Overlap and limits |
|---|---|
| [Microsoft, Software-defined batteries](https://www.microsoft.com/en-us/research/publication/software-defined-batteries-2/) and [article](https://www.microsoft.com/en-us/research/uploads/prod/2017/01/2016-CACM-software-defined-batteries.pdf), abstract and extracts | Different batteries in a mobile device, software control, prototype microbenchmarks and simulations. Closest application precedent. Our enclosure needs separate validation. |
| [Jongerden et al.](https://ris.utwente.nl/ws/files/5413780/pds-21-jongerden.pdf), extract | Discharge schedules compared with a kinetic model optimum. Switching and continuous sharing allow different decisions. |
| [Scheduling of energy storage](https://pubmed.ncbi.nlm.nih.gov/34092104/), abstract | Optimal scheduling across capacities and power limits. Check whether the limits depend on remaining energy before applying the theorems. |
| [Multi-layer optimisation](https://arxiv.org/abs/2408.16507), abstract | Joint sizing and power sharing with temperature, degradation and mass over a driving cycle. The NCA–NMC result depends on the application. |
| [Predictive control with converter modeling](https://www.mdpi.com/1996-1073/18/20/5462), extracts | State estimation and conversion losses already appear in predictive control. We still need low-power characteristics. |
| [Q-learning for two packs](https://link.springer.com/article/10.1007/s42452-026-09755-y), abstract | All strategies delivered the required 730 Wh across 243 simulations. Better balance alone cannot establish extra usable energy. |
| [liionpack](https://github.com/pybamm-team/liionpack), README | PyBaMM and a circuit network could support the passive control. Maintenance mode. Active control and mixed chemistry support in one simulation remain unverified. No installation or new submodules. |

## Patents

We read parts of claim 1 in three US grants. [US11495982B2](https://patents.google.com/patent/US11495982B2/en#claims) covers aircraft propulsion with energy and power modules and monitoring of charge and health. [US11038364B2](https://patents.google.com/patent/US11038364B2/en#claims) describes resistance adjustment during charging. [US11901749B2](https://patents.google.com/patent/US11901749B2/en#claims) relates disconnection to different overcharge protection states. The review leaves other claims, patent families and freedom to operate unresolved.

## What to settle before simulation

1. I-0058 compares constant shares with a schedule set before startup. Both know the power request and neither updates stocks from measurements. A failed heuristic leaves other schedules open.
2. Propose a separate linear program. For a fixed scenario and time step Δt require S[i,k+1] = S[i,k] − Δt p[i,k], 0 ≤ p[i,k] ≤ b[i] S[i,k+1] and total power equal to demand. Maximize a common load profile multiplier. Physical units are Wh for S, W for p, h for Δt and 1/h for b. I-0058 uses normalized quantities.
3. The worst corner belongs to the I-0058 box. With fixed demand and monotone constraints its optimal plan also works for better states. Even perfect information cannot raise the worst-case guarantee above that corner's optimum. This model-specific argument needs independent review. More time bins may help even when sensing adds nothing.
4. For jointly realizable scenarios without a single worst corner, compare the best common plan with the smallest scenario optimum under perfect information. The gap bounds the gain from adaptation. Stop reinforcement learning work if the gain cannot cover sensing and control costs after accounting for uncertainty. A positive gap still requires distinguishing scenarios in time.
5. Separately compare the device with the best homogeneous and passive designs in the same geometry. Include a mass budget, losses, idle power and cutoff conditions. At 2.16 W and 25°C compare time to first service violation and output Wh. Equal power over equal time delivers equal energy. Pulse profiles require a separate protocol.

## Search scope

English web searches covered publishers, arXiv, Microsoft Research, Google Patents and GitHub. Terms included “heterogeneous batteries scheduling maximize lifetime”, “software defined batteries”, “dual chemistry battery power split MPC”, “dual battery reinforcement learning”, “open-loop optimal discharge scheduling multiple batteries uncertain initial state”, “state-dependent power limits”, “high power high energy battery power distribution” and “liionpack parallel cells”. We screened discharge control and close comparators, separating charging and supercapacitor systems. The extracts reviewed yielded no exact I-0058 match. Review adjustable robust optimization and full papers before any novelty claim.
