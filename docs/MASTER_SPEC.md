# AMPERES master research specification

## 1. Scope and deliverables
AMPERES unifies the earlier AMPERE/JOULE discussions under one repository name. It is an architecture-neutral research programme for **recoverable electrical work**. A battery is only one possible realization. Study compact rechargeable electrical storage first; compare energy harvesting, fuel-consuming systems and thermally regenerated storage separately. Do not equate gross energy release, stored heat, charge capacity, power or conversion efficiency with useful electrical energy. The output is an atlas of feasible, infeasible and undetermined material-state cycles, candidate property requirements, validated models, and safety-gated technoeconomic frontiers. No discovery, priority, prototype, or research completion is claimed.

## 2. Mechanism families
| Family | Stored free energy / work resource | Candidate transition | Principal limitation |
|---|---|---|---|
| Electrochemical | Redox, chemical potentials | Intercalation, conversion, metal transfer | Transport, side reactions, cycle life |
| Molecular configurational | Metastable conformers/isomers | Redox-coupled switching | Retention vs release, actual terminal work |
| Structural | Phase, defects, ordering | Solid-state phase transition | Hysteresis, strain, fatigue |
| Mechanical | Elastic/pressure state | Electromechanical conversion | Transducer volume, creep, rupture |
| Gradient | Concentration, chemical potential | Selective ion transport | Mixing losses, restoration work |
| Thermal | Heat/exergy relative to environment | Thermoelectric or thermochemical conversion | Carnot/exergy bound, heat sink |
| Electric/magnetic | Field energy/polarization | Capacitive/inductive conversion | Breakdown, leakage, material and geometry limits |
| Hybrid | Coupled mechanisms | Controlled sequence of steps | Cross-coupled losses, balance of plant |

The rows overlap physically; never sum the same free-energy difference more than once. Reject unsupported speculative state transitions. Include commercially mature conventional devices as eligible winners.

## 3. Search direction
Classify states and conserved inventories; generate admissible transitions; compute bounds; enumerate charge/storage/discharge/reset sequences; test reservoir closure; derive property gaps; assign candidate materials; evaluate kinetics and interfaces; integrate packaging and safety; compare with baselines. Do not search all combinations of elements blindly. Start with small enumerations and an exact oracle; only escalate to large graphs after controls pass.

Counterfactual design: for target delivered energy, retention, load, lifetime and cost, find the smallest realistic changes in a declared parameter vector relative to a baseline. Distance must be physically scaled, not an arbitrary sum of incomparable units. Joint property constraints and covariance prevent independent impossible combinations. Use robust feasibility rather than single-point optimization. Report which constraints bind, how much improvement is necessary, whether there is a known material realization, and what measurement would distinguish alternatives.

## 4. Data and interfaces
Use typed SI fields, source IDs, measurement conditions, uncertainty distributions or bounds, material composition, structure, phase, charge, state of health, process lineage, and missingness reason. Preserve raw provenance, exact version, license, checksums and replicate identities; do not treat derived or copied measurements as independent. Store records in Markdown and machine-readable JSON/CSV. Prefer public sources, never commit credentials or redistribute restricted databases.

Candidate schema: id, family, state_graph, inventory, reservoirs, transition_parameters, realization_evidence, external_ports, device_geometry, bill_of_materials, process_graph, service_profile, energy_ledger, uncertainty, safety_status, evidence_level, source_ids. Null means missing and blocks a qualified ranking where mandatory. Separate hypothetical, computed, reported and independently validated.

## 5. Implementation plan
Python 3 standard library for early exact graph/ledger checks; NumPy/SciPy, graph library, constrained optimization and PyBaMM only after versions and model inputs are frozen. Use existing DFT/MD tools (Quantum ESPRESSO, LAMMPS, ASE, validated potential models) rather than inventing solvers. Materials Project, OQMD and literature are inputs, not evidence that a full device works. Reserve C++/CUDA for profiled bottlenecks: enumeration, sparse arrays, transport ensembles and uncertainty sweeps. Initial workstation assumption: 16 CPU cores, 128 GB host RAM, RTX 3070 Ti (8 GB nominal VRAM, verify actual device). Plan bounded batches, checkpointed runs, FP64 CPU reference, mixed precision only with error tests. No GPU speedup claimed. Do not run atomistic calculations before chemistry and source gates.

Proposed layout: data/raw manifests (not unrestricted copies), data/processed, analysis/ for reproducible scripts, experiments/Rxx/ for protocol/run/results/review, research/graph.json for gates, claims/questions/decisions/sources/iterations/tasks for durable records. Keep failed runs and frozen inputs. A static HTML cockpit or SVG atlas is a later presentation layer, not a scientific result.

## 6. Deliverables by evidence
D0 concept; D1 literature and prior-art matrix; D2 analytic/solver controls; D3 sourced candidate atlas and exclusions; D4 calibrated device predictions with uncertainty; D5 independent replication; D6 qualified-laboratory proposal or negative closure. A documentation commit is D0 only.
