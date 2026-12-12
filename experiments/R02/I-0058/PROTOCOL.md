# I-0058 · Sharing power without measuring remaining energy

Draft based on 694a3e2. Keep the 0.75 low-ceiling fraction and small rectangular uncertainty set from I-0057. The earlier analysis allowed the controller to see realized capability. Can a schedule planned once for the worst corner meet the normalized external demand of 0.41 without observing module stocks after startup?

Set q_max = (0.41/0.99 + 0.002)/(1−0.02), with normalized adverse stocks S0 = 0.75×0.79 and S1 = 0.25×0.50 and ceiling coefficients b0 = 0.98 and b1 = 3.92. A constant split can supply at most b0 S0/(1+b0) + b1 S1/(1+b1) over one time unit. Derive this from each module's endpoint limit. Predict a bound strictly below q_max.

Divide one time unit into N equal bins. In each bin assign module 0 the smaller of q_max and b0 times its current adverse stock divided by (1+b0/N). Assign the remainder to module 1. Subtract planned withdrawals from both adverse stocks. Require nonnegative stocks and each rate at or below its module's final power ceiling in every bin. Constant rates make the endpoint sufficient. Use no post-start stock measurements.

For realized internal demand q ≤ q_max, apply the same fractions to q as planned for q_max. Assume the demand is known in these units and the regulator implements the split without delay. Actual initial stocks and ceiling coefficients are at least the adverse values. Smaller withdrawals therefore preserve feasibility by monotonicity. The guarantee depends on these physical and information assumptions.

Test N in {2, 4, 8, 16, 32, 64, 128}. Predict at least one pass. Report the first tested passing count and every failure. Check the closed-form constant withdrawal update for both stocks in every bin against an independent cumulative sum implementation. Require identical feasibility flags except within 10⁻¹⁰ of zero margin. Compare adverse margins with all corners of the actual parameter box and record the smallest margin. No random sampling or fitting. Preserve inputs, code, environment, commands, output and error streams, and outcomes. R03 remains unchanged.
