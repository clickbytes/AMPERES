<!-- Generated from simulation-plan.json by simulation_plan.py --write -->
# Simulation and inference plan

Draft. Each arrow carries a work product. The [research gates](graph.json) also
require independent review before the next stage. A node records a proposed
task, not a result. The diagram shows the continuation path for surviving cases.
A stop or missing input does not advance later stages.

See the [methods and worked deduction](../docs/SIMULATION.md) and
[dependency choices](../docs/DEPENDENCIES.md). Check [current status](../STATUS.md) for the next gate.

```mermaid
flowchart TD
  scope["R00 · Audit the proposed distinction"]
  service["R01 · Define the service"]
  scope --> service
  atlas["R01 · Encode transitions and sources"]
  scope --> atlas
  balance["R02 · Verify the physical ledger"]
  service --> balance
  atlas --> balance
  bounds["R02 · Derive necessary conditions"]
  balance --> bounds
  curves["R03 · Reconstruct reference curves"]
  balance --> curves
  bounds --> curves
  identify["R03 · Test what the data resolve"]
  curves --> identify
  cycles["R04 · Enumerate closed cycles"]
  bounds --> cycles
  identify --> cycles
  inverse["R04 · Solve for required changes"]
  cycles --> inverse
  screen["R05 · Classify each bounded case"]
  inverse --> screen
  realize["R06 · Find a joint realization"]
  screen --> realize
  dynamics["R07 · Validate rates and transport"]
  realize --> dynamics
  resolution["R07 · Check spatial resolution"]
  dynamics --> resolution
  control["R07 · Compare admissible controls"]
  resolution --> control
  device["R08 · Close the complete device"]
  control --> device
  production["R08 · Account for production and life"]
  device --> production
  compare["R09 · Apply gates and compare"]
  production --> compare
  replicate["R10 · Replicate and recheck prior art"]
  compare --> replicate
  decision["R11 · Propose validation or close"]
  replicate --> decision
```

## Deliverables and stopping rules

| Task | Required output | Review |
| --- | --- | --- |
| R00 · Audit the proposed distinction | Reviewed literature and patent comparison, bounded question and strongest competing explanation. | Stop duplicates, narrow partial overlaps and block unresolved access gaps. |
| R01 · Define the service | Envelope, ports, duty, cutoffs, reset, reference IDs and target definitions. | Separate external resources and nominal examples from matched comparisons. |
| R01 · Encode transitions and sources | Sourced states, joint property ranges, transition stoichiometry, controls and observation lineage. | Keep missing values explicit. Require a sourced example per admitted family. |
| R02 · Verify the physical ledger | Unit, inventory, charge, work, heat, entropy and rate checks with independent counterexamples. | Reject violations. Separate missing inputs from demonstrated failures. |
| R02 · Derive necessary conditions | Outer bounds on available work, retention and power with assumptions and uncertainty. | Prove coverage of the proposed class before using a bound to exclude it. [I-0008](../iterations/I-0008.md) separates rate and cost with two exact loads under known loss. [I-0016](../iterations/I-0016.md) shows why the passive load rate must be allowed to differ from hold leakage unless a joint constraint is sourced. |
| R03 · Reconstruct reference curves | Analytic controls and calibrated trajectories for matched conventional and alternative controls. | Require held-out measurements, calibration limits and convergence under refinement. [I-0011](../iterations/I-0011.md) verified synthetic solver fixtures. [I-0013](../iterations/I-0013.md) shows that a single current trace can leave constant-power work undetermined. |
| R03 · Test what the data resolve | Observable parameter combinations, uncertainty sets, matched reference Wh and unresolved measurements. | Carry indistinguishable models forward together. Block unsupported denominators. [I-0014](../iterations/I-0014.md) supplies a synthetic one-step observation choice with cost, bounded error and abstention. |
| R04 · Enumerate closed cycles | Canonical ordered cycles and rejection traces compared with an exhaustive small-instance oracle. | Check every prefix, full reset and duplicate handling. Preserve path-dependent distinctions. |
| R04 · Solve for required changes | Minimum joint property shifts, active constraints, alternate solutions and reported solver gaps. | Compare against direct optimization and stratified search on held-out families at matched cost. |
| R05 · Classify each bounded case | Verified exclusion, unresolved case or model witness with sensitivity and a forward replay. | Archive exclusions. Request missing evidence for unknowns. Only surviving hypotheses proceed. |
| R06 · Find a joint realization | Material, phase, interfaces and process evidence for the same property tuple. | Block combinations assembled from incompatible samples, states or conditions. |
| R07 · Validate rates and transport | Reduced dynamic model with loss, retention, degradation and uncertainty traces. | Require independent reference cases and validity limits for each scale transfer. |
| R07 · Check spatial resolution | Resolution decision and error budget, including local 2D or 3D results if justified. | Refine only for an unresolved spatial effect. Report residuals and mesh and time convergence. |
| R07 · Compare admissible controls | Fixed or optimized baseline and decision on feedback. Optional RL comparison for adaptive control. | Require independent replay, equal observations and control costs. Retain the baseline if learning adds no robust gain. The [I-0014](../iterations/I-0014.md) one-step design is a prospective baseline for observation choice. |
| R08 · Close the complete device | Terminal traces and mass, volume, conversion, sensing, control and parasitic loss ledgers. | Re-evaluate the control with the actual overheads. Reject envelope or service violations. |
| R08 · Account for production and life | Supply, yield, life, cost and impact intervals on the same bill of materials. | Record missing process evidence and avoid double counting intermediate operations. |
| R09 · Apply gates and compare | Safety disposition and separate evidence classes for the matched Pareto comparison. | Exclude unsafe designs and segregate unqualified or external-resource cases. |
| R10 · Replicate and recheck prior art | Independent reconstruction, discrepancy log and updated novelty comparison. | Reopen unsupported conclusions in a new iteration with preserved inputs. |
| R11 · Propose validation or close | Qualified-lab review proposal or documented bounded negative outcome. | No physical work is authorized. Early stops never mark later gates accepted. |
