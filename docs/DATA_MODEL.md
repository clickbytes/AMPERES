# Parameter space and data contract

The initial 24 descriptors form six domains, not 24 independent dimensions of nature. They are a reporting vocabulary; constraints and correlations live in the state graph. A value is valid only for a stated material, geometry, state of health, scale, service and conditions. Do not normalize incompatible observations or synthesize missing measurements.

| ID | Descriptor | Unit / reporting contract | Direction |
|---|---|---|---|
| D1.1 | Delivered volumetric energy | Wh/L of complete bounding envelope, matched service | high |
| D1.2 | Delivered gravimetric energy | Wh/kg of complete device | high |
| D1.3 | Round-trip efficiency | fraction of electrical input returned, same boundary | high |
| D1.4 | Retention/self-discharge | retained fraction at frozen storage time and temperature | high |
| D2.1 | Deliverable power | W at matched duration, thermal and cutoff limits | high |
| D2.2 | Recharge time | h to declared state of charge at matched input service | low |
| D2.3 | Cycle life | equivalent full cycles until frozen end-of-life criterion | high |
| D2.4 | Calendar life | years under declared storage/use conditions | high |
| D3.1 | Supply availability | production, grade, reserves/resources, geography/date | contextual |
| D3.2 | Material specification | required purity, form, defects, phase; feasibility and yield | contextual |
| D3.3 | Material procurement cost | currency/year per kg of specified grade and per device | low |
| D3.4 | Substitutability/resilience | alternative qualified suppliers/materials; concentration | contextual |
| D4.1 | Manufacturing energy | kWh/device including declared upstream boundary | low |
| D4.2 | Process complexity | unit operations, tolerances and process maturity | contextual |
| D4.3 | Equipment and operating cost | currency/year per good device at scale | low |
| D4.4 | Good-device yield | fraction passing quality specifications | high |
| D5.1 | Thermal stability | documented operating/fault limits and heat-release evidence | gate |
| D5.2 | Toxicity/exposure | species-, dose-, route- and context-specific evidence | gate |
| D5.3 | Reactivity/flammability | classified hazards and compatibility under use/failure | gate |
| D5.4 | Fault consequences | electrical, mechanical, thermal and chemical scenarios | gate |
| D6.1 | Climate impact | kg CO2e/device and per lifetime delivered kWh | low |
| D6.2 | Water use | L/device and per lifetime delivered kWh, region | low |
| D6.3 | Recovery/recycling | mass fractions by material and recovered quality | high |
| D6.4 | Waste | kg by classification per device and lifetime delivered kWh | low |

A parameter record includes id, subject_id, descriptor, numeric_value or categorical_value, unit, conditions, uncertainty (kind, bounds or distribution and method), evidence status, source_id and locator, lineage_id, measurement_date, model/version if computed, applicability and missingness_reason. Exactly one quantitative or categorical value unless missing; never use zero to encode unknown. Retain correlations through covariance groups or joint samples. Record a unit conversion separately rather than overwrite raw observations.

## Candidate ledger
Required conceptual entities: state (composition, amount, phase/configuration, charge, geometry, free energy, uncertainty, source), transition (from/to, signed stoichiometry, reservoirs, work and heat, kinetics, reversibility, competing side paths), cycle (ordered steps, charge/rest/discharge/reset, restored inventories), device (BOM, volume/mass ledger, controls and ports), process (input/output inventory, yield, time, cost and hazards), service profile (load, rest, input, ambient, cutoff and EOL), evidence (source and measurement lineage), hazard (gate status and reasons). An abstract graph may have unknown material realization; it must not enter a qualified Pareto ranking.

## Comparison output
Every candidate result includes nominal and actual/modelled delivered Wh separately; A-E and equivalent mAh only for the declared comparison denominator; power, efficiency, retention and lifetime throughput; cost and environmental vectors; safety and feasibility class; interval or distribution; active constraints and uncertainty; baseline IDs, input hashes, model version, code revision and review status. Partition the frontier into measured, calibrated, exploratory and excluded candidates. A single aggregate score may be shown only as an explicitly weighted sensitivity analysis after all hard gates; publish the unweighted frontier first.

## Minimal counterfactual output
For target A-E=150 and fixed geometry, the nominal threshold is 16.2 Wh. This does not imply a realizable device. Report lower/upper bounds on target delivery, required changes per parameter, dependence on assumptions, evidence for joint feasibility, active constraints, unresolved measurements, competing solutions and solver certificate/gap. If the necessary change is chemically impossible within the bounded class, record the exclusion; if no candidate is found but the bound is not certified, report unknown.
