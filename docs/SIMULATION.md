# How to simulate a cycle and infer what it would require

Draft engineering plan, 2026-12-12. [Work graph](../research/SIMULATION_PLAN.md) · [Physics](PHYSICS.md) · [Service definitions](BENCHMARK.md) · [Data contract](DATA_MODEL.md)

Start with a small question. Can a controllable transition preserve energy during storage, then release enough **electrical** work on demand to justify the switch and its supporting hardware? Compare it with the best direct path in the same envelope. A conventional cell may win. The first step remains the [R00 audit](../experiments/R00/PROTOCOL.md) of prior work and patent claims. The following design does not freeze a protocol or authorize a run.

## Three different graphs

| Graph | Nodes and edges | What it answers |
| --- | --- | --- |
| [Work plan](../research/simulation-plan.json) | A task consumes the outputs of its predecessors. The graph is acyclic. | Which result must be reviewed before another task can start? |
| Physical system | A state contains inventories, configuration, fields, temperature, control mode and relevant history. A transition updates them together. Cycles are essential. | Can an ordered sequence recharge, retain, deliver and reset? |
| Evidence for one prediction | Source and sample IDs feed observations, parameter estimates, bounds and predictions. Version each update and retain shared parents. | Which measurements support a prediction and which independent test could overturn it? |

### A candidate physical loop

```mermaid
flowchart TD
  A["Restored inventory"] -->|Electrical input| B["Charged"]
  B -->|Storage interval| C["Retained"]
  B -->|Leakage| L["Lost to heat"]
  C -->|Direct path| D["Discharged"]
  C -->|Metered switching work| G["Switched"]
  G -->|Electrical delivery| D
  G -->|Competing loss| L
  D -->|Restore counter-reaction and controls| A
  L -->|Account for losses and reset| A
```

This diagram represents branches of a model. Each arrow needs a physical law and evidence, including the reset arrows. A transition may consume multiple species at once. Store a signed stoichiometric column and check all reactants before allowing it. A simple walk through species names can omit a required reactant. [S-0012](../sources/S-0012.md) describes a precedent in electrochemical reaction networks.

For reaction extents in mol, use `n_next = n + S Δξ` with amounts in mol and dimensionless stoichiometric matrix S. Test nonnegative inventories at every step, elemental and charge balance including counter-reactions, and the declared final inventory. A zero sum of net changes alone permits impossible orderings. Track external ports, control state, side products and irreversible ageing separately. Treat two paths as equivalent only if all future-relevant state, time, costs and outputs agree.

## Work backwards from the load

This symbolic example is a proposed test for H1, H2 and H4. No rate, material or achievable performance is asserted.

1. Fix the complete envelope and a service. For a target A-E of 150, require `E* = 1.5 E_ref` using positive matched delivered Wh. The [nominal example](../data/reference.json) gives 16.2 Wh for planning. Actual matched reference Wh remain unknown. At fixed power, also require the specified power until cutoff for the target duration.
2. Consider a uniform population with first-order storage loss `k_s` and storage time `t_s`. Its retained fraction is `r = exp(-k_s t_s)`. Requiring at least `r_min` gives `k_s ≤ -ln(r_min)/t_s` for `0 < r_min ≤ 1` and positive time.
3. During discharge let productive conversion and heat-only loss compete with constant rates `k_e` and `k_h`. With `K = k_e + k_h > 0`, the fraction of the retained population taking the productive path by time `t_d` is the integral of `k_e exp(-K t)` from zero to `t_d`. Thus `f_e = (k_e/K) [1 - exp(-K t_d)]`. Set `f_e = 0` if both rates vanish. Rates are in s⁻¹ and times in s.
4. Let `V_a` be the volume in L available to the **complete active pair** after packaging and controls. Let `u` be reversible work density in Wh/L of that pair, `η` the conversion fraction on the productive path, and `E_aux` the separate discharge overhead in Wh. For this model the optimistic useful energy is bounded by `V_a u r f_e η - E_aux`. The bound assumes no other work source and no recovery from the loss path.
5. A necessary condition is **`u ≥ (E* + E_aux)/(V_a r f_e η)`** in Wh/L for a positive denominator. A known zero factor precludes positive delivery in this model. An unknown factor leaves the question open. A switched path must justify the active volume it displaced as well as the energy it consumed.

This bound can rule out a class only if even its most optimistic allowed tuple falls short with uncertainty included. A passing tuple still needs a compatible material, sufficient instantaneous power and acceptable losses. The approximation breaks down for changing rates, interacting populations or spatial gradients. Replace it with a validated dynamic model where needed.

**What to measure next.** A trace of the remaining population in this example identifies K at best. The same trace can correspond to heat-only decay or productive conversion. Seek paired population and signed terminal-power traces under the same conditions, with independent heat and auxiliary accounting. If conversion efficiency is unknown, the electrical trace may constrain only a product of parameters. Report that combination and the remaining uncertainty.

## Forward simulation and inverse search

| Step | Method and output | Reason to refine or stop |
| --- | --- | --- |
| R01–R02 · bookkeeping | Integer or rational checks on a small finite graph. Use the correct free energy for the boundary and check equilibrium limits. | A missing counter-reaction blocks closure. An unmetered resource invalidates a closed electrical comparison. |
| R03 · time response | Start with a lumped model of charge, populations, losses and temperature. Integrate rates and algebraic port constraints. Fit on calibration data and predict withheld load and rest traces. | Compare voltage, cutoff time, delivered Wh and retention against frozen uncertainties. If different parameters fit equally well, keep a joint set. |
| R03 · reference physics | For a suitable Li-ion control, compare reduced and porous-electrode models such as SPM, SPMe and DFN in [PyBaMM](../sources/S-0013.md). Use a separate law for each other mechanism. | More detail must explain discrepancies on independent curves. An equilibrium voltage check such as [Cantera's example](../sources/S-0016.md) cannot replace a loaded discharge trace. |
| R04–R05 · search | Bound graph size, transition multiplicity, inventory grid and horizon. Enumerate ordered paths independently on tiny cases. Use pruning with proven upper bounds for larger cases. Optimize continuous properties for each surviving structure. | Replay proposed witnesses forward. Compare against exhaustive results, stratified search and direct constrained optimization. Preserve solver gaps, timeouts and counterexamples. |
| R06–R07 · material and scale | Check the joint property tuple in one compatible material system. Seek atomistic estimates only for a limiting missing quantity such as a barrier. Resolve transport along one spatial coordinate first when appropriate. | Escalate to 2D or 3D when an unresolved spatial effect such as nonuniform current or temperature could change the decision. Verify conservation at interfaces and convergence over mesh and time step. |
| R08–R10 · device | Recompute with complete volume, converters, control, degradation, production and evidence for the [24 descriptors](DATA_MODEL.md). Replicate with an independent implementation or held-out evidence. | Apply [safety gates](SAFETY.md) before any qualified comparison. Preserve excluded, unqualified and external-resource cases separately. |

In every forward replay, integrate `V_terminal I_out dt / 3600` with seconds to obtain Wh at the declared boundary. Keep gross delivery and net delivery distinct. Count each overhead exactly once, including reset and standby in the full cycle. Never subtract an internal loss a second time from already metered terminal work. Record charging input separately for round-trip efficiency.

For the inverse problem, distinguish design choices, jointly attainable properties and uncertain nuisance parameters. Freeze scales for a distance such as `max_i |p_i - p0_i| / scale_i` with positive scales in corresponding units. Minimize it subject to matched service and hard constraints. Report the individual shifts, sensitivities and alternate optima. An optimistic feasibility search asks whether **any** allowed tuple works. A robust design must satisfy the service across the declared uncertainty set for the chosen design. Do not select the most convenient uncertainty realization as a design variable.

| Outcome | Required evidence | Next action |
| --- | --- | --- |
| Excluded within a stated class | Certified upper bound below target or complete finite rejection in that class | Archive the certificate and assumptions. |
| Unknown | Missing data, unresolved discrepancy, nonconvergence or incomplete search | Record the observation or tighter bound that could change the decision. |
| Model witness | Joint tuple and reproducible trajectory satisfying the modeled constraints | Test realization, full device overhead and independent replication. |

## Which calculation could change the decision?

Use the first unresolved question to choose the next calculation. If missing observations dominate the uncertainty, improve the evidence before refining a mesh or training a policy.

```mermaid
flowchart TD
  Q{"What is unresolved?"}
  Q -->|Feasibility| B["Inventory and work bounds"]
  B -->|Upper bound below target| X["Archive bounded exclusion"]
  B -->|Still possible| F["Replay a reduced model"]
  Q -->|Prediction error| F
  F -->|Indistinguishable parameters| M["Seek a discriminating observation"]
  F -->|Unresolved gradients| S["Refine spatial transport"]
  Q -->|Choice of action| P{"Could feedback change the next action?"}
  P -->|No| O["Optimize a fixed design or schedule"]
  P -->|Yes| C["Compare feedback with a fixed schedule"]
  C -->|Validated simulator and repeated decisions| R["Optional RL versus predictive control"]
```

### When learning could help

| Decision | First comparison | Optional extension |
| --- | --- | --- |
| Which closed sequence exists? | Exact enumeration on bounded instances and constrained search | Learned proposal ordering, with every candidate checked independently and no exclusion based on its score |
| Which expensive static evaluation to run next? | Stratified sampling and sensitivity analysis | Bayesian optimization for performance, or experimental design for uncertainty reduction. [S-0014](../sources/S-0014.md) is a precedent for selecting charging protocols. |
| Which action to take now, given a history of noisy observations? | Optimized fixed schedule, dynamic programming on small instances, model predictive control (MPC) | Reinforcement learning (RL) for repeated sequential control with delayed consequences. [S-0015](../sources/S-0015.md) compares learning with optimal control in a charging problem. |

### Optional R07 feedback test

Use this branch only if an action can influence future opportunities and feedback could improve on an optimized schedule. A passive device needs a fixed-path baseline only. A single static choice of material gives no reason to train a controller.

- **Environment.** A calibrated, independently checked simulator advances the hidden inventory, temperature, loss and health states. A controller sees only declared observations such as terminal voltage, current, measured temperature, elapsed time and their history. Charge the observer's sensing and compute costs to the device.
- **Actions.** Choose an admissible mode, switching time or setpoint within the service contract. The simulator enforces conservation, operating limits, reset and cutoff. End and record invalid trajectories. A reward penalty cannot authorize a forbidden action.
- **Objective.** For a fixed delivered duty, minimize total input Wh over complete cycles subject to retention, life and all hard limits. Fail incomplete duty and unclosed resets. For a capacity study freeze a separate delivered-Wh objective. Never reward a hidden model quantity in place of metered output.
- **Test.** Freeze training, tuning and test splits by source and family, observations, horizons, seeds, uncertainty scenarios, effect threshold and resource budgets. Include tuning, training and failed calls. Compare paired outcomes against the strongest admissible baseline, including MPC where applicable. Log constraint violations, deadline misses and inference cost.
- **Decision.** Replay on withheld disturbances and an independent model. Keep the simpler controller if the gain vanishes under model error, overhead, equal compute or uncertainty. An RL gain concerns control of that model. It does not validate H6, which needs a separate held-out comparison of inverse search methods.

## First bounded pilot after R00

If a distinct question survives, freeze the inputs, hashes, uncertainty model, seeds, commands, tolerances and independent review plan **before** running the corresponding stage. Start from the four control families proposed in [R00](../experiments/R00/PROTOCOL.md). Use a hand-auditable finite example with a direct path and a switched path. Check these failures before scaling up.

| Perturbation | Required behavior |
| --- | --- |
| Delete a counter-reservoir or leave a switch unreset | Flag the open inventory or control state. |
| Reverse two steps so a required input arrives late | Reject the infeasible prefix even if the final sum balances. |
| Duplicate an identical edge | Do not count another physical option. |
| Replace useful conversion with heat-only decay | Preserve the decay trace while losing the claimed electrical delivery. |
| Omit a rate, force a timeout or fail convergence | Report unknown and preserve the failed case. |

These are proposed controls. No simulation, ranking, policy training or stage acceptance is recorded here.
