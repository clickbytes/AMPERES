# R03 · I-0023 · Frozen sampled-power work bounds

2026-12-12 UTC. Parent eedc1e8. T-0004 and Q-0006 preparation. Motive. [I-0021](../I-0021/RESULT.md) exhibits clock discontinuities and partial sample boundaries. Test a synthetic metrology method only. No integration of HYDRA samples. Deterministic Python standard library, CPU, no seeds or external inputs. Seal implementations and protocol before execution. Preserve commands, exits, environment and streams.

Let t be elapsed seconds from a known onset. Output power P in W is nonnegative, bounded by the stated floor/ceiling on [0,b], and L-Lipschitz where L is specified. Each sample (t_i,p_i,e_i) imposes p_i−e_i≤P(t_i)≤p_i+e_i. Sample times precede the earliest possible stop a. Actual stop τ∈[a,b], and delivered work ∫₀^τ P(t)dt. The pre-stop curve is the restriction of a feasible extension on [0,b]. The sharp lower envelope is max of floor and p_i−e_i−L|t−t_i|; the sharp upper envelope is min of ceiling and p_i+e_i+L|t−t_i|. Inconsistency if at any point lower>upper. Because each envelope is feasible when consistent, integrate lower to a and upper to b. For rectangle-only case the floor and ceiling apply continuously without Lipschitz. Unknown time origin or unsupported between-sample guarantee requires abstention.

| Case | Floor/ceiling W | L W/s | Samples (t,p,e) | Stop [a,b] s | Prediction |
|---|---|---:|---|---|---|
| sparse | 0 / 3 | .02 | (0,2.16,0),(20,2.16,0) | [20,20] | [41.2,45.2] J |
| noisy | 0 / 3 | .02 | (0,2.16,.01),(20,2.16,.01) | [20,20] | [41,45.4] J |
| bracket | 0 / 3 | .02 | (0,2.16,0),(20,2.16,0) | [20,22] | [41.2,49.56] J |
| rectangle | 2.1384 / 2.1816 | none | none | [17990,18010] | strictly straddles 38880 J |
| inconsistent | 0 / 3 | .02 | (0,2.16,0),(10,3,0) | [10,10] | inconsistent |
| unknown | unsupported | none | (20,2.16,0) | [20,22] | abstain |

Primary integrates exact Fraction envelopes by partitioning at sample times and pairwise affine intersections. Repeat independently integrates the same piecewise envelopes by an active-segment walk or exact line clipping without sharing code. Require discrete agreement and 1e-10 J absolute agreement, report cuts and width. Show that trapezoidal integration of central sampled powers alone cannot certify target 43.2 J in sparse case. Preserve nulls and failure reasons. This is a declared uncertainty model, not an instrument specification or a measured reference.
