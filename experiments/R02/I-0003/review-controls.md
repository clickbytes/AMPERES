# I-0003 · Independent review of physical controls

**Disposition — pass for the specified controls.** All 18 distinct cases
agree with the manual judgments below, including all seven intended
violations. I authored the numerical optimizer independently of the controls
author and saw the controls only after sealing and execution. This review
does not certify my own optimizer. No solver or control was rerun.

I compared the [frozen protocol](PROTOCOL.md), [physical conventions](../../../docs/PHYSICS.md),
[predictions](control-design.md), [implementation](controls.py) and the raw
[first](runs/first/controls.stdout) and [repeat](runs/repeat/controls.stdout)
captures. The control script and design SHA-256 values match [inputs.json](inputs.json).
Both captured stdout hashes match the same [manifest](runs/manifest.json)
entry value, both stderr files are empty and both recorded exit codes are zero.
The execution revision was `4979bd9cf490b37bb7cc73ffdb5ce4eb6608bf21`.

## Manual checks

Each judgment applies to its own predicate. The two mutations distinguish
core conservation from charge conservation. The raw details agree with the
following checks independently of the script's aggregate pass flag.

| IDs | Satisfy | Violate | Reason |
|---|---|---|---|
| D | D1 | D2 | W s has SI exponents (1, 2, −2) in kg, m, s. W alone retains −3 in time. |
| M | M1, M3 | M2 | One X and one Y core enter. Only the X⁺ + X products give (2, 0). |
| C | C1, C2 | C3 | The incoming charge is +1 in elementary units. X⁺ + Y and X⁺ + X retain +1. X + Y gives 0. |
| G | G1, G2 | G3 | Adding 2 J other useful output gives 9, 10 and 11 J against a 10 J ceiling. |
| S | S1, S2 | S3 | Total input is 8 + 2 J. Subtracting output leaves +1, 0 and −1 J. |
| K | K1 | K2 | The forward/reverse coefficient ratio must be 1/2. The reciprocal 2 violates the rule well outside the sealed absolute tolerance of 1e−12. |
| U | U1 | U2 | One hour at 1 h⁻¹ gives exposure 1. Over 3600 s the respective exposures are 1 and 3600. |

The base transfer cancels the electron lost by X against the electron
gained by Y⁺. These symbolic cores suffice for that reaction. A device
would additionally require explicit countercharges and reservoir balances.

G counts total nonexpansion work exported by a closed discharge at fixed
temperature and pressure without another driving input. Its upper limit
is −ΔG for the entire inventory in joules. S instead counts the control
port as an input during a complete cycle. With all inventories restored,
one bath at absolute temperature Tb and no other exchanges,
`W_in − W_out = Q_to_bath = Tb ΔS_universe`. The residual in joules
has the sign of entropy production. Equality in either test is a reversible
limit. The two fixtures describe separate boundaries.

K requires interpreting the protocol gap as a **standard** molar free
energy difference. For matching rate units and standard-state factors,
`exp(−ΔG°/RT) = exp(−ln 2) = 1/2`. At equilibrium the product-to-reactant
activity quotient equals 1/2, so the two fluxes match and the actual
reaction ΔG vanishes. This convention is explicit in the sealed design.
The gain g compares effective rates in different operating phases.
No equilibrium coefficient ratio for those phases follows from K.

## Scope of the bound

The [derivation](derivation.md) requires the surviving fraction to carry a
proportional share of W0. For a cross-check set `u = exp(−kh)` and
`a = gd/h`. Both exponents kh and gkd are dimensionless. Gross recovery
is `u − u^(1+a)`, strictly concave for 0 < u < 1 with zero endpoints.
Its unique maximum occurs at `u = (1+a)^(−1/a)`, consistent with the
reported optimum. For tied rates and h ≥ d, a ≤ 1 and the gross fraction
is at most `u(1−u) ≤ 1/4`. Increasing a strictly improves every interior
value, which supports the stated gain trend. Only c = 0 represents the
passive reference. Subtracting c once accounts for external overhead as
a fraction of W0 and permits negative net values.

At nominal minimum gain the best net fraction already equals the target.
The prescribed rectangle includes that point and also the same rate with
an additional 0.01 cost. Thus its best value is the target and its worst
is at most 0.79 in exact arithmetic. An unresolved verdict follows from
the design of this challenge, even for an exact optimizer.

These are separate synthetic checks. They cannot establish that an actual
switch realizes g independently of cost, that microscopic reverse paths
obey detailed balance, or that a cycle restores its reservoirs. Perfect
collection, a single homogeneous rate per phase and no competing discharge
losses restrict the conclusion. A system with independent storage and
delivery paths can fall outside the tied-rate exclusion. Feasibility,
terminal power, charging efficiency and material ranking remain open.
