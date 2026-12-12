# AMPERES · Research iteration review

**Later update.** [I-0059](ATLAS_RESEARCH_REVIEW.md) recovered the DHFL supplement, refined the solar evidence, checked the full I-0057 classification table and reviewed the later NASA failures. The table below preserves the earlier assessment.

**3 of 12 stages accepted.** We still need complete measurements for P30B, a high-energy control and an alternative control at 2.16 W and nominally 25°C. Public P30B sources checked this round yielded specifications, pack data or digitized constant-current curves. We need a matching trace with conditions, measurement boundary and reuse rights. [Status](../STATUS.md) · [R03 requirements](REFERENCE_EVIDENCE_HANDOFF.md) · [P30B catalogue review](../experiments/R03/I-0029/CATALOGUE_FOLLOWUP.md)

| Direction | What changed the decision | Next step |
|---|---|---|
| DHFL and 27S4CFL | First mechanism to reconstruct. The paper shows a mediator effect. Attempts to access the supplement failed. | Map inventory, charge and work to each trial. Compare timed and continuous mediation for the same mixture, including reset. |
| Two passive modules | Changing the mix alone falls short under the tested losses. The continuous synthetic optimum drops from 0.44307 under ideal conditions to 0.39037 with example overhead. The target is 0.410. | Obtain jointly achievable retention, power, volume and losses. |
| Lumped cell model | Relaxation reduced mean absolute error during rest from 40.7 to 14.8 mV on a new LG M50T. Under load it saved only 0.56 mV against a predicted minimum of 5 mV. | Keep the simple control under load. Add states and parameters when they improve the relevant profile. |
| Constant power | NASA RW17 and RW18 delivered 6.404 and 6.006 Wh near 15 W. RW18 temperature is unreliable. | Separate calibration from replay. Account for initial state, temperature and cutoff. |

[DHFL](DHFL_SUPPLEMENT_LEAD.md) · [Load bound](../experiments/R02/I-0043/RESULT.md) · [Rest on E](../experiments/R03/I-0038/RESULT.md) · [Load on F](../experiments/R03/I-0040/RESULT.md) · [NASA comparison](../experiments/R03/I-0050/RESULT.md)

## Work order

1. The data agent screens R03 measurements. The reviewer repeats the screen from source records. R04 follows R03 acceptance.
2. The model agent maintains the lumped model and energy checks. Meanwhile the team can sketch the DHFL graph, identify missing observations and test methods on available data.
3. Move to a spatial model once a gradient or transport limit affects the prediction. Consider reinforcement learning after establishing the model, fixed schedules and exact search on small cases.

[Candidates and delegation](CANDIDATE_REVIEW.md) · [Agent workflow](AGENT_WORKFLOW.md)

## Reproducibility and evidence

The archive check compares recorded results and failures with logs. Offline replay reproduces 16 computational trials from files in Git. These checks cover consistency and reproducibility. Stage acceptance also requires suitable data and independent review. [Recent results check](../research/check_iteration_results.py) · [Synthetic replay](../research/replay_synthetic.py)
