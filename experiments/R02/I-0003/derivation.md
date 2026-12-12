# I-0003 · Analytic envelope and inversion

This derivation uses the [frozen model](PROTOCOL.md) at 4d7353d. It assumes
that a single constant leakage rate describes the whole inventory during the
hold. On demand the only remaining process releases work at a constant
fractional rate proportional to that leakage rate. Costs are independent of
the chosen rates within each optimization. Perfect collection and the absence
of other discharge losses make this an optimistic model.

## Global optimum

Set `r = h/d` and `x = k d`. Both variables and the gain `g` are dimensionless.
With `d > 0`, varying `x` over the nonnegative real line covers every allowed
`k` in inverse seconds. The gross fraction and its derivative in `x` are

```text
F(x)  = f + c = exp(-r x) [1 - exp(-g x)]
F'(x) = exp(-r x) [(r + g) exp(-g x) - r].
```

For positive finite `r, g`, the bracket decreases strictly from `g` to a
limit of `-r`. At its unique zero the original objective reaches its global
maximum because the derivative switches from positive to negative there.
The gross fraction vanishes at zero and in the limit at infinity. Subtracting
the same cost everywhere preserves the maximizer. Thus

```text
x* = log(1 + g/r) / g
k* = x* / d
M(r,g) = max F = [g/(r+g)] exp[-(r/g) log(1 + g/r)].
```

The reported passive column is `M(r,1) - c`. Only its cost-free rows represent
the passive comparator. For any `r >= 1` and tied rates, put `u = exp(-x)`.
Then `F = u^r (1 - u) <= u (1 - u) <= 1/4` by completing the square. This
bound covers the continuum of hold ratios in H0, including the endpoint.
Any nonnegative overhead only lowers the bound.

## Existence, uniqueness and monotonicity

At any fixed positive finite `x`, increasing `g` strictly increases `F`.
Evaluating the larger gain at the smaller gain's positive optimizer already
beats the previous maximum. Therefore `M` increases strictly with gain.
Likewise increasing `r` decreases `F` strictly at positive `x`. Evaluating the
shorter hold at the longer hold's optimizer proves strict decrease of `M`
with hold ratio.

The formula for `M` is continuous. As `g` tends to infinity at fixed `r`,
the prefactor tends to one and `log(1 + g/r)/(g/r)` tends to zero. The
limit is one. In the protocol `1/4 < T + c < 1` for every nominal cost.
Consequently `M(r,g) = T + c` has exactly one solution above unity and it
is the least feasible gain. That solution rises strictly with either hold
ratio or cost when the other is held fixed. Since `M` depends only on
`g/r`, the minimum gain at fixed cost is proportional to the hold ratio.
No extension to rates varying in time or to independent hold and discharge
mechanisms follows from the proof.

## Fixed design and numerical method

For each nominal gain and rate, set `a = 0.9 k*` and `b = 1.1 k*`. Increasing
cost lowers the fraction with slope minus one. Unimodality in the rate puts
the minimum at one of `a, b` with cost `c + 0.01`. The maximum occurs at the
interior critical point with cost `c`. The implementation checks its location
and includes it alongside the two endpoints. These extrema describe a
single installed design subject to variation. The gain stays fixed.

[analytic.py](analytic.py) evaluates the original objective at the analytic
optimum with `log1p` and `expm1` to reduce cancellation. It doubles gain
from unity until the residual `f(k*) - T` is nonnegative, then bisects,
retaining a negative left residual and a nonnegative right residual. It
reports the right endpoint once relative width normalized by that endpoint
is at most `1e-13` and its residual is at most `1e-12`. These internal
stopping criteria leave the protocol's comparison and verdict rules intact.
Floating-point signs approximate the exact inequalities. The printed
bracket is a numerical diagnostic without directed rounding.

Failure to bracket within 64 doublings, failure to converge within 80
bisections, arithmetic failure or missing rows aborts the table. Each
attempted case emits one diagnostic JSON object on stderr. A failed
attempt remains unknown and raises an exception. The proof and code were
prepared before execution without seeing another implementation, derivation
or run output.
