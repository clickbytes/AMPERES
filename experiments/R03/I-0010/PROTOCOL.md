# R03 · I-0010 · Frozen synthetic discharge solver controls

2026-12-12 UTC. Parent d9c5859. Preparation for T-0004 and Q-0006, following the [reference model draft](../../../docs/REFERENCE_MODEL_DRAFT.md). Deterministic Python standard library, CPU, no external data, no seed. Own equations and fixtures below. Seal protocol and implementations by SHA-256 before execution. Preserve commands, environment, streams and exits.

Use z initially 1, Q=3 Ah, discharge current positive, time in seconds. Use V=U−IR, P=VI and high-voltage branch. Stop at first loaded V≤Vmin, empty state z=0 or power fold D=U²−4RP=0. An initial negative D implies no start. An initial zero D terminates at the fold. Use positive P and U and nonnegative R. Regulated cell power is Pout/η+Paux. For the cell cases P=Pout=2.16 W. Integrate cell and output work in J and integrate U I and I²R separately. Event classes are empty, voltage cutoff, fold, infeasible and invalid.

| Case | U in V | R in Ω | Vmin in V | Parameters | Predicted class |
|---|---:|---:|---:|---|---|
| ideal | 3.6 | 0 | 2 | cell | empty |
| resistive | 3.6 | 0.1 | 2 | cell | empty |
| voltage | 2.8+1.4z | 0.1 | 3 | cell | voltage cutoff |
| fold | 2.6+1.6z | 1 | 1.2 | cell | fold |
| onset | 3.6 | 0.1 | 3.55 | cell | voltage cutoff at t=0 |
| infeasible | 2.5 | 1 | 1 | cell | infeasible at t=0 |
| device | 3.6 | 0.1 | 2 | Pout=2.16 W, η=0.9, Paux=0.12 W | empty |
| invalid | 3.6 | 0.1 | 2 | same as device except η=0 | invalid |

Primary integrates dz/dt=−I/(3600Q) on elapsed time. Independently bracket the first event before accepting delivery past it. Repeat integrates 3600Q/I over SOC between start and analytically derived or independently bracketed cutoff, with independent event code. Use nested resolutions and retain coarse/fine values. At least one finer calculation or exact constant-case control is required for every completed positive event. Compare durations and outputs between implementations within 0.1 s and 0.5 J, and used-charge and loss ledger errors within 0.01 C and 0.5 J respectively. For constant U,R compare t*=3600Q/I where empty, including 18000 s for the ideal case. Terminal output is zero at onset/fold at start/infeasible and undefined for invalid inputs. Positive cases must land within 1e-5 SOC of the independent event. Require no missing cases and exact event-class agreement. For the regulated case compare separately net output, conversion loss and auxiliaries. Numerical failure or a mismatched class fails this control. Hypothesis: both routes meet every criterion. Alternative: at least one fails. Results cannot qualify an empirical reference.
