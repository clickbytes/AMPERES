# I-0057 · Robust two-module duty with bounded joint uncertainty

Parent 6b93884. Use the fixed two-module abstraction in I-0019 and I-0041. This is a synthetic sensitivity study. Fractions f are in {0, 0.25, 0.50, 0.75, 1}. Demand is 0.41 for one normalized unit of time. A fraction is selected before the uncertain parameters are known. Allow dispatch to use the realized module capability. This is not a robust open-loop schedule.

Define three uncertainty scenarios, all synthetic:

1. Small component tolerances: low initial stock per unit fraction in [0.79, 0.81], high in [0.50, 0.52], low and high rate ceilings in [0.98, 1.02] and [3.92, 4.08], volume overhead [0, 0.02], efficiency [0.99, 1], upstream auxiliary load [0, 0.002].
2. Larger integration tolerances: same stock and rate bounds, volume overhead [0, 0.05], efficiency [0.95, 1], upstream load [0, 0.01].
3. Joint tradeoff: same bounds as scenario 1 except efficiency varies with volume overhead as eta = 0.96 + 2v for v in [0, 0.02], and s lies in [0, 0.002]. Holding other uncertainty at its worst feasible values, compare the actual interval with the independent bounding box eta in [0.96, 1], v in [0, 0.02].

Use the low-ceiling-first greedy trajectory. For rectangular bounds argue monotonic feasibility in initial stocks, rate ceilings and demand: additional stocks and higher ceilings can reproduce the earlier feasible dispatch, while a lower load can reduce withdrawals. Use this to reduce robust checks to simultaneous adverse corners. For the joint case derive the maximum ideal-equivalent demand (0.41/eta(v) + s)/(1-v) exactly from endpoints and stationary points. Compare with a dense one-dimensional grid. Report the lower bound on deliverable duty by split, worst realized parameter tuple, and classification as robust, conditionally feasible or infeasible within each scenario.

Compare analytical endpoint stock and power checks with an explicitly stepped numerical trajectory at two resolutions. The numerical comparator must use its own integration. Require consistent classifications outside 1e-5 of the analytical duty threshold. Check both stock positivity and endpoint power. Predict that at least one mixed split is robust under small tolerances, no split is robust under larger integration tolerances, and independent treatment of v and eta yields a strictly lower worst-case capability than the declared joint tradeoff for at least one mixed split. Preserve failures, code, input values, command, environment and streams. No random seed. No physical ranges, candidate ranking or R03 change follows.

Run `python -B experiments/R02/I-0057/robust_duty.py` from repository root with separate captured streams. Compare the numeric threshold brackets at 1000 and 2000 steps with the analytic brackets, and leave any result straddling a bracket unresolved.
