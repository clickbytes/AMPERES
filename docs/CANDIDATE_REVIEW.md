# Candidates and next decisions

The [post-Atlas review](ATLAS_RESEARCH_REVIEW.md) separates mechanism evidence from device fit and scheduled control from the value of measurements.

[Compare the four candidates, published results and patents](CANDIDATE_EVIDENCE.md)

**What would make a device run longer?** A second module can help with peak demand, but the electronics take up space and use energy. Measure both costs before choosing a controller.

[Active power sharing and stop rule](HYBRID_PRIOR_ART.md). Bound the value of knowing module states before I-0058. Keep passive sharing as a separate control.

3/12 stages accepted. R03 awaits matched measurements. The list prioritizes questions. Material performance remains unestimated. [Status](../STATUS.md) · [Roadmap](../ROADMAP.md)

| Direction | Evidence | Next decision |
|---|---|---|
| DHFL with 27S4CFL | The authors showed discharge after adding mediator. In a separate trace the electroactive mediator was present during charging. | Reconstruct composition and charge for each trial. Match available amounts of both substances and starting states, and measure regeneration cost before comparing timed and continuous mediation. |
| Two modules with allocated power | Three synthetic mixes in I-0019 served a load that every homogeneous variant missed. | Distinguish the assumed allocation from passive wiring. Find jointly realizable retention, power and energy ranges. Include integration volume and losses. |
| Molecular electron storage by Gosset et al. | Hysteresis and different charge and discharge paths offer a graph identifiability test. | Distinguish competing kinetic schemes and check for a terminal work trace covering restoration of initial inventories. |
| Norbornadiene and quadricyclane | Proposed electrode coupling after light charging and a [separate thermoelectric demonstration](../sources/S-0223.md). | Keep these paths distinct. Check full inputs and net work under S3. |

[R00 literature](../experiments/R00/I-0001/A/sources.md) · [DHFL review](../experiments/R00/I-0001/primary-check.md) · [Synthetic mix](../experiments/R02/I-0019/RESULT.md)

[DHFL access and work balance](DHFL_SUPPLEMENT_LEAD.md) · [Lumped voltage model](DYNAMIC_REFERENCE_MODEL_DRAFT.md)

## Two-module bounds

Use the same boundary for power and energy. For constant output $P$ in W over $T$ in s, let $E_{\mathrm{hold}}$ be available electrical work in J after storage and before shared conversion. If efficiency cannot exceed $\eta_{\max}$, then $E_{\mathrm{hold}} \ge PT/\eta_{\max}$. Add auxiliary energy to the right side when drawn from the same stock outside the converter. Convert quantities measured at other boundaries before applying this bound.

The device must sustain power through cutoff. Just before the end, combined attainable electrical power must support $P$ after converter limits and auxiliary draws on the appropriate side. Account for modules, converter, connections and controls. Use the remaining active volume for energy and power estimates.

Both checks can reject infeasible designs. Passing both still requires a full trajectory, compatible inventories and individual module checks. Compare load-dependent shared efficiency with the ideal I-0019 control using equivalent integration costs where applicable. Quantitative evaluation needs joint retention, power and size data. [I-0019 assumptions and scope](../experiments/R02/I-0019/PROTOCOL.md)

In the synthetic family, maximum ideal load $q_*$ sets the loss budget for each mix. With constant efficiency $\eta$, hardware volume fraction $v$ and upstream auxiliary power $s$, output $P$ requires $P/\eta+s\le(1-v)q_*$. This assumes proportional stock reduction, no concurrent leakage and unchanged power limits per unit stock. If these assumptions fail, compare complete trajectories under common loss boundaries.

Only seven of 48 loss settings let any of the three mixes meet demand. The prediction that 95% efficiency, 5% volume overhead and 0.01 auxiliary draw would suffice failed. The endpoint power bound then excluded every fraction from zero to one for that setting. We need jointly attainable parameters and a real integration budget. [I-0041 losses](../experiments/R02/I-0041/RESULT.md) · [I-0042 continuous fractions](../experiments/R02/I-0042/RESULT.md)

In I-0057 the 0.75 low-power fraction guaranteed 0.413016 normalized power under the specified efficiency–volume relationship. Independent ranges reduced the guarantee to 0.404717 against a 0.410 target. The allowed combinations changed, and dispatch knew realized capability. Collect paired measurements to avoid combining incompatible catalogue values. [I-0057 result](../experiments/R02/I-0057/RESULT.md)

| Area | Measurements from the same case | Model decision |
|---|---|---|
| Modules | Available work after the same storage time and attainable power versus remaining stock. Keep specimen ID and conditions. | Check the entire trajectory. Reject cases whose upper bound falls below demand. |
| Shared electrical path | Efficiency at actual load, converter volume and control draw. Record the side of each auxiliary draw. | Convert terminal demand to module load and check which losses occur together. |
| Control and monitoring | Signals available before allocation, resolution, delay and sensing power. | Separate full-information margin from feasibility under available observations. |

## First mechanism comparison

Compare an optimized mediator-free system, mediator alone, continuous mediation and temporary isolation. Match total material amounts and device boundaries in the last two arms. Match charge budget, storage time, load, cutoff and final conditions across all arms.

Include external control, pumping and reset inputs. Count losses captured at common terminals once. Report uncertainty and final inventory checks. Higher voltage with unknown charge utilization leaves net work unresolved. Clarify DHFL equation 3 before quantitative reconstruction. [Equation and paper scope](../experiments/R00/I-0001/primary-check.md)

| DHFL observation | Model constraint | Missing evidence |
|---|---|---|
| Fig. 2d, mediator added after charging | A discharge path opens after composition changes. Introduction conditions determine mediator state here. | Synchronized time, current and voltage, composition before and after addition, and a balance for restoring the mediator. |
| Fig. 3a–b, mixed cycles | Both components may contribute work. | Mediator-only control and composition during charge and discharge. Identify voltage versus energy efficiency for each plot. |
| Fig. 3c, load change within series | Capacity combines two program segments. | Separate traces, measurement limits and a parallel matched program before comparing degradation. |
| Fig. 5, proposed regeneration | Hypotheses for electron flow and both half-cell transformations. | Justified reactions and measurements on both sides. Balance atoms and charge on every graph edge. |

With matched charging budgets, integrate delivered power from service start to cutoff and subtract auxiliary and reset inputs outside the common terminals. Report charging energy separately and verify inventory restoration over the cycle. For timed minus continuous net work, a positive lower bound supports an advantage under those conditions. A nonpositive upper bound excludes it. An interval spanning positive and nonpositive values leaves it open. A future protocol must specify tolerances and interval construction.

## Agent tasks and dependencies

```mermaid
flowchart TD
    C["Coordinator · question, sources and criterion"] --> A["A · qualify reference data"]
    C --> B["B · model and arithmetic checks"]
    C --> V["C · independent reading and falsification"]
    A --> R{"R03 · matched full-service traces?"}
    B --> R
    V --> R
    R -->|Missing data| M["Method checks · LG M50T and NASA RW17"]
    R -->|Criteria met| G["R04 · closed graph cycles"]
    C --> H["DHFL · inventory, charge and reset"]
    C --> P["Two modules · shared loss budget"]
    G --> F["R05 · constraints and conditions for advantage"]
    H --> F
    P --> F
    F --> Q{"Any feasible design?"}
    Q -->|Within data bounds| N["R06 · material properties"]
    Q -->|Excluded or unresolved| S["Archive result and identify missing measurement"]
```

Prioritize all three R03 controls at 2.16 W and nominally 25°C. Relaxation has the strongest evidence during rest. Keep the simpler baseline for the short load studied. Prepare DHFL source balances and missing observations now. Analyze closed cycles after prerequisite stages pass. [Model tests](REFERENCE_METHOD_LEADS.md)

| Stage | Agent A · data | Agent B · model | Agent C · independent review |
|---|---|---|---|
| Before R03 acceptance | Find comparable traces and map each DHFL trial to its conditions. | Specify signals and units for the balance, missing observations and competing explanations for similar traces. | Independently check trial boundaries, charge conservation and energy attribution from sources without seeing B's result. |
| R04–R05 after R03 | Gather joint power, retention, loss and volume constraints. | Compare closed cycles on small graphs and derive necessary conditions for beating controls. | Reproduce small cases exhaustively and seek a passive counterexample. |
| R06 onward | Match requirements to material properties under comparable conditions. | Check whether data constrain kinetics and the need for spatial models. | Verify coverage and predictions on held-out cases. |

The coordinator receives source records, model and review separately. Before acceptance, check whether trials share a boundary and uncertainty distinguishes the hypotheses. [Agent workflow](AGENT_WORKFLOW.md)

1. Qualify P30B, high-energy and alternative traces at 2.16 W and nominally 25°C first. HYDRA-MJ1 currently checks logger parsing and energy accounting. [Data requirements](REFERENCE_EVIDENCE_HANDOFF.md)
2. After prerequisites pass, begin with a lumped model. Include a passive control with independent power and retention constraints. I-0016 shows it can serve a task missed by switched variants. [Passive control](../experiments/R02/I-0016/RESULT.md)
3. Add spatial detail if observations show transport limits or averaged predictions miss the result beyond uncertainty. Specify a discriminating observation and convergence check first.
4. Keep exact search for small adaptive observation problems. I-0026 found a nominal synthetic benefit that lost its guarantee under changed conditions. Consider reinforcement learning after verifying an advantage on held-out cases at equal budget. [I-0026 result and controls](../experiments/R03/I-0026/RESULT.md)
