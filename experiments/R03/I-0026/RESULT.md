# R03 · I-0026 · When a branching observation strategy helps

The [frozen branching control](PROTOCOL.md) passed. Two exact methods and a reviewer agreed on all 135 candidate-subset/action partitions and 21 fixed guarantees across the three cases. [Capture manifest](runs/manifest.json) records the sealed paired run.

In the nominal case every fixed pair leaves two possible hypotheses. XY leaves H10/H11, XZ leaves H00/H01 and YZ leaves H00/H10. Only the fixed triple guarantees attribution. Starting with X gives H00/H01 on the low branch and H10/H11 on the high branch. The policy uses Y in the first branch and Z in the second. It guarantees attribution within two actions. X is the unique successful root at budget two. All three roots can succeed at budget three.

With touching closed supports the reading vector (0.5,0.5,0.5) is feasible for every hypothesis. In the held-out response case (1,0,0.075) is feasible for H10 and H11. No policy guarantees attribution in either control, even at budget three. These are synthetic worst-case observation models with independent, bounded errors. The experiment defines an exact feedback baseline and a failure check under transfer. It does not establish a need for learning, a real measurement design or empirical performance. R03 remains blocked.
