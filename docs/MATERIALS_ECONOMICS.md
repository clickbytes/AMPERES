# Material availability, manufacturing, cost and lifecycle

A material is not a commodity element. Distinguish geological abundance, reserves/resources, annual production, refining capacity, battery-grade quality, coproduct dependence, price volatility, concentration, substitution and environmental burden. A scarce additive may matter even at low mass fraction. Prioritize C, H, O, N, Fe, Al, Si, Na, S, Mg, Ca and Zn as an exploration heuristic, not as inherently safe or cheap; allow other elements with evidence. Isotopes and nuclear data are not presumed relevant.

## Production graph
```mermaid
flowchart LR
 R[Feedstock and extraction] --> P[Refining and purity]
 P --> S[Material synthesis]
 S --> M[Structure and finishing]
 M --> A[Assembly and quality control]
 A --> U[Use and degradation]
 U --> L[Collection and recovery]
 L --> P
```
Each node: feedstock/material ID, unit operation, inputs/outputs, yield, scrap and recycle routes, power/heat/water, time, equipment, labor, process maturity, hazardous waste, evidence, uncertainty, geography and date. Mass and energy balances use consistent system boundaries; material yield applies recursively to required upstream input. No guessed production process presented as executable synthesis. Separate observed process from hypothetical route and laboratory from industrial scale.

BOM includes active and inactive material, container, electrical/mechanical converter, safety and controls. C_unit = Σ material procurement + conversion operations + labor + amortized equipment + overhead + scrap handling + QA + packaging (avoid double-counting intermediate costs). Allocate by annual volume, utilization, yield and financing; report scale sensitivity. No invented vendor prices. Convert price currency/year transparently. Use low/base/high scenarios for costs, yields, availability and process energy. Calibrate conventional cases to BatPaC; extend only where necessary, not a duplicate lithium cost model.

## Full lifecycle
L = Σ E_out,k; C_life = acquisition + charging energy + maintenance + replacements + disposal - defensible salvage (discount costs and delivered energy consistently where levelized). Report C_life/L, delivered kWh/kg and per currency unit, and embedded production energy / lifetime output. Separate energy payback from round-trip efficiency. Lifecycle inventory cradle-to-gate and cradle-to-grave: CO2e, water, waste, toxicity indicators and recycling yield per device and per lifetime delivered kWh. Track geography, electricity mix, allocation, recycling credit and data quality; use ISO 14040/14044 framework as a source to inspect, not claim compliance.

## Data sources and uncertainty
USGS 2026 mineral commodity summaries for reported production/reserves, IEA 2026 for supply-chain scenarios and risk; no treating projections as measured. Supplier quotes and purity-specific prices require timestamp and region. Data records include source, reading level, license, uncertainty, denominator, applicability. Run capacity expansion, energy price, recycling, supply interruption scenarios. Pareto ranking only on compatible functional units and constraints.
