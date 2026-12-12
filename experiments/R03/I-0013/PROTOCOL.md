# R03 · I-0013 · Frozen current-to-power identifiability control

2026-12-12 UTC. Parent 1ac0779. T-0004 and Q-0006 preparation. Test whether one exact current-loaded trajectory fixes predicted constant-power energy in the [draft model](../../../docs/REFERENCE_MODEL_DRAFT.md). Synthetic only. Use deterministic Python standard library, CPU, no external inputs or seed. Seal protocol and programs by SHA-256 before execution. Preserve commands, Python version, exits and raw streams.

Capacity 3 Ah, z0=1, loaded cutoff 3 V, discharge-positive current. Route A uses U=3.06+0.9z V and R=0.1 Ω. Route B uses U=3.12+0.9z V and R=0.2 Ω. No losses beyond the indicated resistance. Assume U and R invariant between matched load comparisons at the same state and no polarization memory. Use the high-voltage branch for P=2.16 W.

- Predict identical full 0.60 A trajectories, exactly V=3+0.9z and t=18000(1−z) s, to empty. Compare a grid at z=i/100 for i=0..100. Require difference ≤1e-12 V and ≤1e-8 s.
- Predict the constant-power voltage cutoff occurs at z=1/75 for A and 2/75 for B. A lasts longer and delivers more work. Require position within 1e-5 SOC, sign agreement, positive duration and independent estimates within 0.1 s and 0.5 J. Primary uses SOC quadrature with refinement, repeat uses independent analytic integration or elapsed-time integration. Verify within 0.5 J of work = power times duration.
- At z=0.5 in both cases, add a 1.20 A observation. Predict A's voltage exceeds B's by 0.06 V. Require ≤1e-12 V error. Recover U and R from two exactly matched distinct-current samples within 1e-10 V and Ω. Repeat current or unmatched state must abstain.
- Predict ±0.01 V prediction bands at the second current are disjoint. A midpoint observation with radius 0.04 V admits both routes, requiring abstention. Report the two admissibility sets, the overlap and cutoff classifications. A wider interval permits ambiguous observations in the overlap.

The alternative is that any predicted equality, inequality or abstention test fails. Report that case without retuning. This test constrains transfer under the assumed model family. It supplies no eligible reference measurement or stage acceptance.
