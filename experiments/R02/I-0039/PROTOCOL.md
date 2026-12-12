# I-0039 · Verify a one-state polarization branch

Parent c785b7c. Synthetic R02 follow-up, no stage acceptance change. Implement the isothermal constant-parameter branch from [the dynamic model draft](../../../docs/DYNAMIC_REFERENCE_MODEL_DRAFT.md). Do not use any measured LG M50T data or transfer its fitted parameters into this test.

Use discharge-positive current I in A, elapsed time in s, discharged charge q in Ah, and polarization p in V. Fix U=3.7 V, R0=0.02 Ω, R1=0.04 Ω, τ=60 s, and C1=τ/R1 in F. Use a known baseline state q=0, p=0, and a distinct unknown-initialization control represented by q=0, p=0.03 V. Apply these prescribed computational segments in order: 20 s at 0 A, 75 s at 1.5 A, 25 s at −0.5 A, and 180 s at 0 A. Negative current in the synthetic segment tests signed accounting only.

Compare exact piecewise-constant state updates and analytic integrals with a separately implemented numerical RK4 solution for q, p, source energy, terminal work, series-resistor heat and polarization-resistor heat. Step sizes at most 1 s and 0.5 s, with any segment endpoint on a step. At a current change require the polarization state to be continuous and terminal voltage to jump by −R0 times the current change. Include zero-duration and zero-current limiting cases. Reject nonfinite or nonpositive time constants, negative resistor values and invalid step sizes. Baseline uses positive R1 for the capacitor ledger.

For each segment test source energy minus terminal work equals series heat plus polarization heat plus change in stored polarization energy. Stored energy is C1 p²/2 in J, and heats integrate R0 I² and p²/R1. Source energy is U times transported charge in C. Require nonnegative heat, closure residual at most 1e-8 J in the analytic solution and 1e-5 J in the fine numerical solution, and worst absolute fine comparison error at most 1e-5 J for ledgers and 1e-8 V for the state. Anticipate that the two initial states differ at the start of the first pulse by 0.03 exp(−20/60) V and that the difference decays with elapsed time even under identical forcing. Preserve failures and convergence results.

Use the Python standard library, no seed. Archive the frozen inputs, code, exact run command, environment, exits and outputs. Numerical and analytic implementations must not share their update or integration logic. No calibration or physical validation claim follows from this control.

Run `python -B experiments/R02/I-0039/check_branch.py` from the repository root with separate captured streams.
