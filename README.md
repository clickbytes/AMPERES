# AMPERES

**Research programme for alternative energy storage and recoverable electrical work.**

*Do not assume the battery. Deduce the energy-storage cycle, the matter that realizes it, and the complete device that can deliver useful electricity within a fixed physical envelope.*

**Status:** concept and research initialization (2026-12-12). No new material, device, scientific priority, laboratory safety certification or performance advantage has been established. No prototype is claimed.

## Research question

Can a closed, rechargeable cycle of material states, not restricted to conventional electrode/electrolyte architecture, outperform matched reference devices in useful electrical output per external volume, with defensible cost, supply, manufacturability, lifetime and safety? Which necessary physical changes would make a currently infeasible cycle competitive? Which families can be ruled out under explicit assumptions?

We search transitions and coupled mechanisms before selecting elements. A conventional lithium-ion cell is a control and an eligible winner. A new combination, AI search, graph representation or inverse design alone is not novelty.

## Architecture

```mermaid
flowchart TD
  A[Prior art and patent landscape] --> B[State and transition atlas]
  B --> C[Conservation and thermodynamic bounds]
  C --> D[Closed cycle generation and counterfactual requirements]
  D --> E[Material realization and kinetics]
  E --> F[Geometry, interfaces, converter and packaging]
  F --> G[Manufacturing, supply, cost and life cycle]
  F --> H[Safety and abuse evidence]
  G --> I[Matched service and Pareto frontier]
  H --> I
  I --> J[Independent validation or bounded rejection]
  J --> B
```

## AMPERES-3000: common physical envelope

The initial nominal anchor is the Molicel INR-18650-P30B: 3 Ah, 3.6 V, 10.8 Wh nominal, maximum 18.6 mm diameter, 65.2 mm height, 47 g mass. Its bounding-cylinder volume is about 17.72 cm³ (approximately 610 Wh/L using that envelope). This is not a measured duty-cycle result or the best commercial energy cell. Real benchmarking also needs a high-energy 18650 comparator and calibrated matched measurements. Source: [manufacturer](https://www.molicel.com/product/inr-18650-p30b/).

At identical geometry and electrical service, A-E = 100 × delivered Wh / reference delivered Wh. The reference is 100; 150 means 50% more delivered energy, not 150% round-trip efficiency. Nominal equivalents at 3.6 V: 3,000, 4,500, 6,000 mAh correspond to 10.8, 16.2, 21.6 Wh. These are targets, not predictions.

Every necessary internal component occupies volume and mass. External heat, light, fuel, pressure, chargers, regeneration, converters and consumables must be metered and declared; devices that require them belong in a separate system comparison unless the entire service boundary is matched.

## Start here

| Document | Purpose |
| --- | --- |
| [HYPOTHESIS.md](HYPOTHESIS.md) | Competing hypotheses and falsifiers |
| [Research specification](docs/MASTER_SPEC.md) | Scope, cycle families, search and constraints |
| [Simulation work graph](research/SIMULATION_PLAN.md) | Dependencies, outputs and stopping rules for 19 proposed tasks |
| [Simulation and inference](docs/SIMULATION.md) | Work backwards from a load, simulate a cycle and decide when 3D or learning is useful |
| [Physics and state graph](docs/PHYSICS.md) | Conservation, energy, kinetics and cycle accounting |
| [Fixed geometry benchmark](docs/BENCHMARK.md) | Measurement, normalization and controls |
| [Materials and economics](docs/MATERIALS_ECONOMICS.md) | Production graph, availability, cost, environment |
| [Parameter and data contract](docs/DATA_MODEL.md) | 24 measurable descriptors, evidence schema and comparison rules |
| [Safety](docs/SAFETY.md) | Hard gates and evidence requirements |
| [Prior art](docs/PRIOR_ART.md) | Search queue and candidate gaps |
| [Dependencies](docs/DEPENDENCIES.md) | Reuse and scope of sibling projects |
| [Roadmap](ROADMAP.md) | R00–R11 acceptance gates |
| [Research graph](research/graph.json) | Machine-readable task dependencies |
| [First protocol](experiments/R00/PROTOCOL.md) | Novelty audit before new claims |
| [Agent instructions](AGENTS.md) | Evidence discipline and execution |
| [STATUS.md](STATUS.md) | Current state and blockers |

Research-boilerplate is the methodological reference. The initial scaffold uses an adapted record layout; the upstream toolchain is not assumed to be installed or compatible. No sibling repository is modified.

## Outputs

A traceable atlas of achievable and excluded cycles; minimal physically consistent property changes; reproducible baselines; device-level uncertainty and Pareto frontiers; only then a proposed laboratory validation. Negative results are valuable. No claims of perpetual energy, new fundamental physics or unlimited energy density.

