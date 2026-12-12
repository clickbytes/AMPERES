# Which experiments would change our minds?

12 December 2026 · AMPERES research review · [I-0059](../iterations/I-0059.md) · 3/12 stages accepted

**Keep the research question. Change the work order.** First establish what a conventional cell delivers under the same load. In parallel, use the hybrid model to ask whether knowing the internal state could ever pay for the electronics. Keep DHFL as a test of where the electricity comes from. Pause the search for a winning molecule.

Imagine comparing two cars. One has a larger tank. The other has a clever fuel pump, but the pump takes space and uses fuel. Driving them on different roads will never tell us which change helped. We need the same route, a way to count the fuel used by the pump, and a simple car that is genuinely hard to beat.

[Interactive Atlas](../atlas/index.html) · [Printable comparison](../atlas/review.html) · [Benchmark](BENCHMARK.md) · [Audit trail](../sources/S-0222.md)

## 1. What changed

| Finding | What it changes |
|---|---|
| The previously inaccessible DHFL supplement is available. The high-rate trial used 9 + 36 = **45 mL of electrolyte**. The entire target cylinder holds 17.72 mL. | Close the fit question for that published setup. Keep the mechanism open. Treat any smaller design as a separate proposal. |
| A second mediator yielded higher voltage with lower utilization. The rest-time comparison used yet another mediator. | A higher voltage can come with fewer usable charges. Compare work over a complete trial and retain the identity of each chemical. |
| The synthetic hybrid has **three guaranteed, twelve conditional and five infeasible** entries among twenty combinations of split and assumptions. | Distinguish an uncertain design from one that cannot meet the modeled target anywhere in that range. The twenty entries are scenarios, not independent trials or probabilities. |
| An existing solar study measured a thermoelectric voltage. The Atlas had shown only the electrode proposal for electrical recovery. | Add the indirect conversion path. Keep sunlight and heat conversion separate from electrically rechargeable storage. |
| A recalibrated voltage model lost to repeating the previous measured duration. | Require inexpensive predictors in every comparison. Judge a model on the endpoint that matters to the user. |

These are interpretations of existing records and source checks. No new scientific run, new material ranking, protocol change or stage acceptance occurred. The review does not establish that any design outperforms a battery.

## 2. First resolve the reference problem

The requested service is **2.16 W to the same output interface at nominal 25 °C** until the first applicable stopping event. The maximum outer diameter is 18.6 mm and height is 65.2 mm. The reference label gives 10.8 Wh. Dividing by 2.16 W gives five ideal hours. Neither the label nor the division measures runtime. The [reference record](../data/reference.json) correctly leaves delivered Wh unknown.

**Make the measurement boundary the first field in the data request.** Start by asking for matched bare-cell records for the reconstruction. A regulated output comparison also requires a complete package, output measurements, conversion losses and auxiliary draw. A maximum-size reference cell has no guaranteed clearance for an added converter. Do not compare one side at cell terminals and the other after its electronics.

| Control | Available evidence | What could unlock it |
|---|---|---|
| P30B anchor | Bare dimensions, nominal rating and published curves under other conditions. A digitized copy shares the original evidence. | Original constant-power history, ambient and cutoff metadata, specimen identity, uncertainty and reuse terms. |
| High-energy control | M35A fits on paper. The reviewed NASA curve is constant current. | A compatible series tied to an actual revision and specimen. M35A remains a lead. |
| Alternative | M1B archive lineage and distinct product sheets. HYDRA-MJ1 has limited intervals near 3.19 W. | Link a documented variant to complete compatible records. Require a verified operating program and environmental conditions. |

The [condition inventory](REFERENCE_CONDITIONS.csv) groups the reviewed leads and flags duplicates. The [data handoff](REFERENCE_EVIDENCE_HANDOFF.md) contains draft requests and field definitions. A bounded search refresh found no qualifying trio. [Search scope and limitations](../sources/S-0223.md). No requests were sent.

**Stop repeating broad searches for the same datasheet.** Extend the inventory to one row per physical specimen and measurement boundary as records become available. Ask which common measured profiles already exist across all three roles. Hold back the outcome columns. If a credible intersection exists only at another load, propose an explicitly separate method test. Preserve the 2.16 W question and its unanswered denominator. If a source has no new conditions or provenance, record the duplicate and move on.

Why so strict? [I-0013](../experiments/R03/I-0013/RESULT.md) constructed identical 0.60 A histories with different 2.16 W stopping times. [I-0023](../experiments/R03/I-0023/RESULT.md) showed uncertainty from sparse sampling and the end event. Interpolation cannot supply observations the experiment never made.

## 3. Which paths still deserve attention?

### Hybrid battery · first question for the model

The useful distinction is between adding a second material, changing the schedule and learning from live measurements. Any of the three can change performance. Give each its own comparison.

| Existing result | Interpretation |
|---|---|
| [I-0016](../experiments/R02/I-0016/RESULT.md) | A strong passive control can finish a task missed by switched designs. Its assumed combination of properties still needs physical support. |
| [I-0019](../experiments/R02/I-0019/RESULT.md) | Three mixtures met a normalized demand of 0.410 that both pure endpoints missed under ideal sharing. The calculation permits a power allocation. It does not show that passive wiring implements it. |
| [I-0043](../experiments/R02/I-0043/RESULT.md) | The continuous optimum drops from about 0.44307 ideal to 0.39037 with 5% volume loss, 95% efficiency and 0.01 upstream draw. No split recovers 0.410 within that particular model. |
| [I-0057](../experiments/R02/I-0057/RESULT.md) | With 75% of the lower-power module, linked losses guarantee 0.413016. Independent limits guarantee only 0.404717. The target lies between them. The controller knows the realized capability. |

The last comparison changes **which physical combinations are permitted**. It does not show an improvement in the controller. At 75%, the margin under the favorable coupling is only 0.003016 in normalized units. A claim about a real design requires efficiency, volume and standby consumption for the same hardware at the relevant operating point. None of these numbers has units of watts.

A subtler effect occurs at the opposite end of the grid. At zero share the linked model is infeasible, while the independent model allows some successes despite a lower guarantee. A wider range can include both worse and better outcomes. This is why the new chart distinguishes “some” from “none”. The counts come from the [archived classifications](../experiments/R02/I-0057/runs/primary.stdout).

**Revise the next comparison before freezing it.** [I-0058](../experiments/R02/I-0058/PROTOCOL.md) compares a constant split with one preset schedule. A positive result would demonstrate that changing the split over time can help. A failure of that heuristic would leave better schedules open. Neither result alone measures the value of sensing.

There is a useful check on the premise. If one admissible scenario has the smallest stocks and ceilings and the largest known internal demand, its feasible schedule works for all easier scenarios by reducing withdrawals in proportion to demand. Conversely even an informed controller has to serve that worst case. Under these assumptions the best preset and informed worst-case guarantees coincide for the same admissible actions. This reasoning assumes an ideal regulator with known demand, monotone constraints and no additional state-dependent costs. It says nothing about average performance. [Earlier argument and limitations](HYBRID_PRIOR_ART.md). It still needs independent review.

For a future protocol, use the same time grid and action limits to compare the best common plan with the smallest of the per-scenario optima. The latter is an optimistic ceiling. A positive difference only matters if observations distinguish the cases before action is needed and the gain pays for sensing. Check this first on plausible scenarios with competing strengths, such as more energy but less deliverable power. Require evidence for each joint scenario. Freeze that as a separate comparison. Do not run it as a hidden extra arm of I-0058.

### DHFL and 27S4CFL · first question for chemistry

The [supplement and trial register](../sources/S-0222.md) changes the priority. Use this chemistry to study charge attribution and restoration. Postpone packaging work on the reported high-rate arrangement.

- **Geometry.** The 45 mL total belongs to S11b–c only. One side alone requires 36 mL. This excludes that apparatus within the fixed cylinder before counting tanks or controls. It cannot exclude a different formulation or a smaller device.
- **Voltage and capacity.** Table S2 places 27S4CFL and DHAQ at about 65% and 58% utilization respectively. The higher-voltage alternative used less of the stored reactant. Neither number is a complete-device energy yield. Table S1 reports theoretical charge per litre of one liquid.
- **Time and identity.** S10 compares rests with a different mediator. Waiting longer is a different intervention from controlling mediator access. S11a uses selected cycles near 22 ± 1 °C. S12 flags temperature as a potential confounder.
- **Cycle accounting.** The approximately 0.7 V increase after addition and the approximately 80% efficiency reported for mixed cycling answer different questions. The 200-cycle record combines contributions and changes current density. Preserve the unresolved [equation 3 discrepancy](../experiments/R00/I-0001/primary-check.md).

The next useful evidence is a matched comparison of continuous and timed access with the same starting inventories and charging budget. Include mediator-only and no-mediator controls for attribution. Require a justified balance for both electrodes and a way to distinguish the contributions. Count pumping, gating, separation and restoration outside the measured terminals once. Record charging energy separately. The [R01 counterexample](../experiments/R01/I-0002/RESULT.md) explains why more terminal samples alone may never identify the internal source.

### Gosset reservoir · retain as a mechanism control

The [two-electron case](https://pubmed.ncbi.nlm.nih.gov/32101420/) is useful for representing a bond change and different forward and reverse potentials. It does not specify how much electricity the whole device can deliver. Reopen device work when the counter-reaction, active concentration, voltage under load, retention and reset are documented together. Until then use it to test whether a graph can preserve competing explanations.

### NBD/QC · retain as a separate solar comparison

The [Wang paper already in R00](../sources/S-0223.md) supplies a positive example of heat conversion to an electrical signal. The reported 0.18 mV is voltage. About 0.1 nW is an estimate based on chip performance. The separate continuous run used a different concentration. These results belong to a solar system. Keep optical charging, direct electrode recovery, electrical triggering, heat conversion and net load power as distinct paths. Reopen the output question with matched dark-hold work and all external inputs.

## 4. What the models actually predict

| Test | Result | Decision |
|---|---|---|
| [LG rest transfer](../experiments/R03/I-0038/RESULT.md) | Mean absolute error fell from 40.650 to 14.806 mV over 25 rests on one held-out cell. | Keep relaxation for this use. The rests share a specimen. |
| [LG loaded pulses](../experiments/R03/I-0040/RESULT.md) | Improvement of 0.562 mV missed the prespecified 5 mV. The time constant hit the search boundary. | Keep the simpler loaded baseline. This was a different specimen and task. |
| [NASA first step](../experiments/R03/I-0054/RESULT.md) | Fixed voltage map 34.492 s mean absolute error versus 48.945 s with charge scaling. All predictions were too long. | Descriptive comparison with known outcomes. |
| [NASA sixth step](../experiments/R03/I-0055/RESULT.md) | Fixed map 146.176 s versus 163.001 s scaled. The map lost on RW18 and predicted too long for all three. | A relative win can still leave a large absolute error. |
| [NASA seventh step](../experiments/R03/I-0056/RESULT.md) | Refit 260.222 s, fixed map 187.616 s, previous duration 110.153 s, charge-scaled previous duration 74.006 s. | Recalibration failed its prediction. Retain the two simple sequential baselines. |

The NASA comparisons involve three specimens measured repeatedly in one archive at 15 W. Their prediction histories differ. Do not pool the nine durations as nine independent cells or infer that one method always wins. RW18's first temperature channel remains unusable. For the next validation distinguish a new cell from a later cycle of a known cell. Require errors in seconds, signed bias, absolute work error and uncertainty at the cutoff. At fixed power, work and duration share the same evidence.

## 5. What the map can and cannot tell us

The 494 quinones are calculated records with 22 properties. The initial and reduced shapes are static coordinates. The [data notes](../atlas/data/README.md) identify a structure mismatch, a voltage outside the article's stated range and a basis-set discrepancy. Retain these warnings. Empty bins depend on sampling, selected axes and resolution. More projections do not create independent evidence. The library does not establish a connection to any of the four research paths.

The [rest collection](../atlas/data/rest/README.md) contains 43,230 readings in 30 histories from eight specimens. Many minutes from one cell cannot stand in for many cells. Preserve source, specimen, conditioning direction and nominal charge level. Voltage after disconnection cannot measure delivered energy under load.

**The most useful next addition is a link between a claim and its test conditions.** For every proposed comparison store source version, specimen or chemical inventory, state before and after, electrical boundary, load, temperature, time, uncertainty, missing data and reset. Link a property to a transition only when identity and conditions are justified. Group derived copies with their original experiment. Keep separate views for measured, calculated, proposed and missing values.

The existing [CSV contract](TRACE_VALIDATION_DRAFT.md) already covers most of the measurement fields. Reuse it. Keep the [Design lab](../atlas/index.html#design) as a necessary energy and power check. It cannot certify simultaneous material properties, dynamics, packing or safety. No new submodule or server resolves a missing measurement.

## 6. Decisions and stop rules

| Priority and owner | Deliverable | When to proceed or stop |
|---|---|---|
| 1 · Data curator and independent reviewer | One compatibility table for the three reference roles, grouped by source and physical specimen. Identify the common measurement boundary first. | Proceed to a frozen validation plan only when records, rights, cutoff, uncertainty and independent groups support it. Otherwise document the missing field and keep R03 blocked. |
| 2 · Model reviewer | Clarify what I-0058 can falsify. Specify best preset and ideal-information comparisons separately with identical actions and cost accounting. | Stop work on feedback for the objective if even the optimistic gain cannot cover measurement and control costs. |
| 3 · Chemistry reviewer | Assign each reported trial to one inventory. Resolve equation 3 or preserve competing balanced interpretations. | Proceed to a bounded work reconstruction only when scales, phases, conditions and attribution can be audited. A positive gain requires a lower uncertainty bound above zero after all incremental costs. |
| 4 · Validation reviewer | Freeze same-cell and unseen-cell comparisons, data groups, prediction time, uncertainty and absolute accuracy requirements before revealing targets. | Keep failed forecasts. Require useful errors against simple baselines, including signed cutoff error. |
| 5 · Atlas maintainer | Make comparison conditions and source dependencies visible. | Decline cross-source joins without a verified key. Keep physical feasibility and data coverage separate. |

**Hold off on reinforcement learning and 3D simulation.** Revisit learning only after the control comparison shows a meaningful opportunity, observations arrive in time, and exact or model-based methods face a demonstrated limit. [I-0026](../experiments/R03/I-0026/RESULT.md) shows how a branching advantage can disappear when readings overlap. Revisit spatial simulation when a measured gradient or transport effect changes a decision beyond uncertainty and a convergence check is available.

The [working hypotheses](../HYPOTHESIS.md) survive with narrower priorities. H0 remains viable. H1 needs net terminal work and restoration. H2 and H4 motivate the timed-access comparison. The present evidence supplies no new support for H3 or H5. H6 needs a held-out family, matched computational budgets, conventional optimization and source-leakage controls. Neither an interactive chart nor a successful software test establishes predictive advantage.

**Bottom line.** Keep R03 open, R04 gated and the denominator unchanged. The next milestone is a comparison that could fail for a clear, measurable reason. The historical decisions and negative results remain intact.
