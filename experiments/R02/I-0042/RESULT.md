# I-0042 · Continuous split exclusion at mild overhead

The [protocol](PROTOCOL.md) was frozen at b7df0ec. The shell run exited zero. The Lipschitz bound is 1.24 and the grid spans 10,000 intervals. [Captured values](runs/primary.stdout)

| Case | Ideal-equivalent demand | Fraction at maximum endpoint margin | Maximum margin | Grid upper bound |
|---|---:|---:|---:|---:|
| Ideal | 0.410000 | 0.652388 | +0.152270 | +0.152332 |
| Mild tested overhead | 0.464820 | 0.739616 | −0.100134 | −0.100072 |

Both maxima are interior stationary points in the exponential regime. The separate transition-time grid calculation brackets each analytic maximum. The negative upper bound excludes every continuous split for the mild overhead tuple, since the total power at the endpoint is a necessary condition. The ideal positive maximum alone does not certify full duty. I-0019 separately supplies ideal feasible witnesses. The reported maximizing fraction concerns endpoint margin at a fixed demand and is not an optimum for physical devices. No stage acceptance changed.
