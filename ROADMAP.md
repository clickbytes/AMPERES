# Research roadmap — 12 fixed acceptance gates

Progress is accepted stages / 12, separate from document coverage and branch activity. At initialization 0/12. Each gate requires frozen inputs, explicit hypothesis, reproducible result and independent review. A bounded negative result can close a stage when the gate is satisfied; blocked is not passed.

| Stage | Task | Dependencies | Acceptance |
|---|---|---|---|
| R00 | Prior-art and patent audit | none | Search logs, comparison matrix, source records; narrow at least one testable unresolved question or stop novelty branch. |
| R01 | State, reservoir and property atlas | R00 | Versioned schema and at least one sourced example per admitted mechanism; units, context, external ports and unknowns explicit. |
| R02 | Physics and achievable-property bounds | R01 | Independent dimensional, stoichiometric, charge, thermodynamic and kinetic checks; counterexample suite and uncertainty rules. |
| R03 | Reference reconstruction | R02 | Reproduce analytic controls and measured benchmark curves within frozen tolerances; high-energy and alternative controls included. |
| R04 | Graph generation and counterfactual optimization | R02, R03 | Enumerate bounded cycle classes; compare exact oracle and conventional optimizers, no duplicate paths or hidden reservoirs. |
| R05 | Physical exclusion and ranking | R04 | Certify bounded infeasibility or retain uncertain cases; report sensitivity, necessary property changes and assumptions. |
| R06 | Materials realization | R05 | Candidate species and transitions with sourced structure, joint parameter ranges, feasible synthesis evidence or explicit unknown. |
| R07 | Kinetic and multiscale validation | R06 | Converged or bounded free energies, rates, retention, transport and side reactions against independent controls. |
| R08 | Complete device and production model | R07 | Closed mass/volume ledger, converter, duty cycle, BOM, process yield, lifecycle and supply scenarios. |
| R09 | Safety-gated Pareto comparison | R08 | Matched geometry and service; uncertainty-aware frontier; reject unsafe, segregate unqualified and external-resource candidates. |
| R10 | Independent replication and novelty recheck | R09 | Independent solver or held-out empirical evidence, repeated literature/patent audit, reproducibility packet. |
| R11 | Laboratory validation proposal or closure | R10 | Qualified-lab review and high-level measurement plan with stop conditions, or documented negative result; no physical work implied. |

## Decision graph

The [agent workflow](docs/AGENT_WORKFLOW.md) assigns parallel tasks, independent checks and decisions for each iteration, starting with the R03 evidence gap.
The [next research decisions](docs/NEXT_RESEARCH_DECISIONS.md) link the completed controls to choices about simulation, inference and adaptive measurement.

The [simulation work graph](research/SIMULATION_PLAN.md) expands these dependencies into proposed tasks. The [method guide](docs/SIMULATION.md) explains the physical cycle, inverse problem and optional feedback test. The acceptance gates and denominator stay unchanged.
```mermaid
flowchart TD
  R00["R00: Prior-art and patent audit"]
  R01["R01: State, reservoir and property atlas"]
  R02["R02: Physics and achievable-property bounds"]
  R03["R03: Reference reconstruction"]
  R04["R04: Graph generation and counterfactual optimization"]
  R05["R05: Physical exclusion and ranking"]
  R06["R06: Materials realization"]
  R07["R07: Kinetic and multiscale validation"]
  R08["R08: Complete device and production model"]
  R09["R09: Safety-gated Pareto comparison"]
  R10["R10: Independent replication and novelty recheck"]
  R11["R11: Laboratory validation proposal or closure"]
  R00 --> R01
  R01 --> R02
  R02 --> R03
  R02 --> R04
  R03 --> R04
  R04 --> R05
  R05 --> R06
  R06 --> R07
  R07 --> R08
  R08 --> R09
  R09 --> R10
  R10 --> R11
  R05 --> X["Excluded or unknown: retain evidence"]
  R10 --> Y["No advantage: bounded negative closure"]
```

H1–H5 can branch after R00. Do not promote results across families without transfer evidence. Revisit prior art before committing to any alleged novelty. Report percentages only against this fixed denominator; if scope changes, make a versioned decision. First action: run R00 search, compare closest prior art and freeze R01 pilot only after the discriminating question survives.
