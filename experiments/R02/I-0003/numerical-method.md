# R02 · Independent numerical method

Role: numerical author. The only model specification used here is the [frozen protocol](PROTOCOL.md). I did not consult the other implementations, derivations or results, evaluate a case or execute this code before submission. The model inputs are exact design choices. Solver tolerances below control numerical work only. The acceptance criteria are those in the protocol.

## Objective and rate search

For each row, convert the dimensionless ratio into a hold in seconds by multiplying by the fixed window in seconds. The searched variable is a rate in s⁻¹. Both exponential arguments are dimensionless. The objective and cost are fractions of initial reversible work. The charge input never enters this calculation. A tied-rate row with nonzero cost is a hypothetical control. Only the zero-cost tied row is the passive comparison at its hold.

I use the original objective at trial rates. No analytic optimal rate, derivative root or optimality equation enters the code. A shape check is needed because a local maximum alone would not justify an upper bound. On positive rates, the logarithm of the gross fraction is the sum of a linear term and the logarithm of a strictly increasing, strictly concave release fraction. The logarithm is increasing and concave, so this sum is strictly concave. The gross fraction vanishes at zero and in the infinite-rate limit and is positive in between. Its single peak persists when the constant cost is subtracted.

1. Begin with the interval from zero to the reciprocal hold. Double the right endpoint until the value at half that endpoint exceeds the value at the endpoint with a numerical margin. The shape check excludes any larger maximizer.
2. Contract by golden-section value comparisons until the interval width is at most `1e-15` times the positive left endpoint. Retain the midpoint. Expand both ends outwards by twice the final width. Evaluate both expanded endpoints afresh and require that the midpoint exceeds each by a margin. This last test verifies containment independently of earlier search choices, including ties.
3. For any enclosed rate in `[a,b]`, retention cannot exceed retention at `a` and the released share cannot exceed release at `b`. Both factors are nonnegative. Their product minus cost bounds the peak above. The midpoint gives a feasible lower estimate. Pad both bounds for arithmetic error and reject a gap above `1e-12`.

## Gain search and installed uncertainty

At fixed positive rate, increasing gain strictly raises delivery. Testing a higher gain at the previous maximizing rate therefore also implies a strictly higher optimized value. The search starts with a tied upper bound below target and doubles gain until a verified feasible lower bound reaches target. If the tied bound does not separate from the target, this pilot stops that case for review. It does not extrapolate a gain below one.

Bisect only on verified sides of the target. An inconclusive midpoint leads to quarter and three-quarter probes. If all three are inconclusive, stop. Retain the feasible right endpoint when relative gain width is at most `1e-12`. Report the feasible rate and its actual objective there. The gain is a numerical approximation from above. Its left and right certificates and residual are retained.

Freeze this reported gain and rate before the installed-interval check. Cost enters with slope minus one, so the minimum takes the larger cost and the maximum takes the smaller cost. The single peak rules out an interior minimum. Evaluate both endpoint rates at the larger cost. Require the entire verified peak interval inside the installed rate interval, giving the nominal peak at the smaller cost as the maximum estimate. No new design is chosen. Apply the protocol's guard band, checking that the padded extrema still give the same verdict.

## Diagnostic contract

The script uses standard-library decimal arithmetic with 48 significant digits. The absolute numerical pad is `1e-42`. The two nonpositive exponentials are bounded by one. A small relative error in a positive exponential argument magnitude z changes its exponential by a first-order factor bounded by z exp(−z), which is at most one. For normal-range arguments, the pad leaves several decimal orders beyond the rounding scale of this short expression. This is a numerical safeguard, not formal interval arithmetic. The independent analytic check remains essential. Final JSON table values use binary floats for interchange. Diagnostics preserve decimal strings.

Each row allows up to 64 doublings per bracket, 192 golden-section cuts and 96 gain iterations. Standard error receives one JSON object per row with bracket checks, selected-peak and tied-peak iteration counts, residual and installed endpoint values when available. Standard output contains the protocol array in row order. A detected failure retains its row with null numerical fields and an unknown verdict, names the failure on standard error and causes a nonzero process exit. Such a result blocks acceptance. Only the coordinator may run the sealed scripts and capture both streams.
