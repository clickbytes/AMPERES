# AMPERES-3000 — fixed geometry and matched service benchmark

## Anchor
REF-01: manufacturer Molicel INR-18650-P30B nominal 3.0 Ah and 3.6 V, maximum diameter 18.6 mm, height 65.2 mm, mass 47 g. Nominal energy 10.8 Wh; bounding volume V = π(18.6/2)^2×65.2 mm³ = 17.7159 cm³; nominal bounding-volume energy density ≈ 609.6 Wh/L; nominal energy divided by maximum mass ≈ 229.8 Wh/kg. Do not confuse these conservative geometry/mass quotients with the manufacturer's 631 Wh/L and 234 Wh/kg ratings, which use its own denominators. Source [S-0001](../sources/S-0001.md). Actual measured delivered energy, cycle life, price and efficiency are unknown until matched evidence is acquired.

REF-02: select a documented high-energy 18650 cell (not preselected as a winner); REF-03: matched low-cost/long-life cell or alternative storage comparator. Add strongest relevant current technologies with revision, purchase date and performance protocol. REF-01 is an accessible power-cell anchor, not a universal state-of-the-art benchmark. Format may later include 21700, pouch or custom geometry as separately versioned envelopes; never mix denominators.

## Service contracts (draft before R03 freeze)
S1: electrically rechargeable, closed material inventory, ambient nominal 25 °C, no external energy during discharge other than permitted thermal management (meter it), matched load power profile at common electrical terminals and declared safe cutoff. Compare cell-level and regulated-device-level separately; include DC/DC converter losses and volume if required. Initial proposed low-rate service is 2.16 W constant regulated output (10.8 Wh / 5 h); add 10.8 W, pulsed load, and higher-power profiles only with qualified data and safe limits. The chosen power levels are design targets, not instructions for laboratory testing.
S2: charge/rest/discharge repeated at matched power and time limits; track retention after 1 h, 24 h, 7 d and 30 d where justified, cycle aging, calendar aging and temperature. Freeze full conditioning, state-of-health criterion, charge protocol, ambient and power before comparison.
S3: harvesting/regeneration with external heat, light, fuel, motion or reagent; meter all input reservoirs, infrastructure and regeneration. Separate reporting; cannot qualify as a drop-in S1 unless full equivalent boundary and use case are satisfied.

Geometry: maximum complete external cylinder includes terminals, enclosure, vents/expansion allowance, electrolyte, collectors, converter, separator, sensors, insulation and protection as needed. Internal volume ledger and mass ledger must close with manufacturing tolerance. A candidate may have different voltage or internal form; service equivalence is measured at the output interface, not assumed by mAh. Record if no compatible terminal/interface exists.

## Metrics
For energy E, mass m, bounding volume V, delivered power P, lifetime throughput L=ΣE_out,k, cost C, define positive-benefit normalized indices, reference = 100. A-E=100 E/E_ref at equal V; A-M=100(E/m)/(E_ref/m_ref); A-P=100 P/P_ref at matched duration and limits; A-C=100(E/C)/(E_ref/C_ref); A-L=100 L/L_ref; A-eta=100 η_rt/η_ref (not η_rt in percent); A-LC=100(L/C_life)/(L_ref/C_life,ref). A-R (supply), A-F (manufacturability), A-S (safety), A-G (environment) are disaggregated evidence vectors first, not invented percentage scores; define direction and normalization per metric if data allow. Nonpositive/unknown denominators: undefined; no imputation in qualified comparisons. Hard safety and physics gates cannot be offset by other advantages.

Equivalent mAh at 3.6 V = 1000 E_Wh/3.6, not actual charge capacity. A-E 125,150,200,300,500 mean nominal 13.5,16.2,21.6,32.4,54 Wh in the same envelope. They are hypothetical thresholds, not predictions. Actual A-E uses measured or consistently modeled delivered reference Wh under same duty; label nominal-target index separately.

## Analytic control
For balanced active electrode capacities qa and qc in mAh/g, q_pair=qa qc/(qa+qc). Example qa=3862, qc=200, mean V=3.5, active fraction 0.7 gives ~466 Wh/kg idealized; no compatibility or full-cell feasibility is established. This checks mass accounting, not an electrochemical prediction.

## Life and economic illustration (synthetic)
| Candidate | Wh | Cost PLN | Cycles | Throughput kWh (no fade) | Cell cost PLN/kWh delivered |
|---|---:|---:|---:|---:|---:|
| Synthetic reference | 10.8 | 10 | 1000 | 10.8 | 0.926 |
| A | 21.6 | 30 | 500 | 10.8 | 2.778 |
| B | 16.2 | 8 | 2000 | 32.4 | 0.247 |

These are arithmetic examples, not Molicel costs/life. Real cost includes degradation, charging, replacements, end of life, time discount if relevant, and uncertainty. Compare Pareto frontiers rather than one arbitrary weighted total.

## Validation
The [draft reference model](REFERENCE_MODEL_DRAFT.md) specifies the cell and regulated-device boundaries, analytic controls and requirements for held-out validation.

Prespecify tolerances from actual dataset uncertainty, repeat independent measurements or calibrate from published curves, identify protocol mismatch, test volume/mass closure and missing data, compare model versus measurement; no nominal-vs-measured mixing. Report conservative intervals and probability of dominance with sensitivity to reference choice. Data extraction scripts, versioned curves, instrument uncertainty, raw results and independent review are mandatory for a validated performance claim.
