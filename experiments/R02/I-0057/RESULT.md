# I-0057 · Synthetic robustness depends on the joint loss set

The [protocol](PROTOCOL.md) was frozen in 90257ff. The run exited zero. Analytic and RK4 brackets agreed within the frozen tolerance at both resolutions, and the coupled extrema agreed with the diagnostic grid. [Capture](runs/primary.stdout)

| Low-ceiling fraction | Small tolerances, guaranteed duty | Larger tolerances | Coupled losses | Independent box around coupled losses |
|---:|---:|---:|---:|---:|
| 0 | 0.384522 | 0.350033 | 0.380519 | 0.372870 |
| 0.25 | 0.397592 | 0.362190 | 0.393451 | 0.385543 |
| 0.50 | 0.410661 | 0.374347 | 0.406383 | 0.398217 |
| 0.75 | 0.417365 | 0.380583 | 0.413016 | 0.404717 |
| 1 | 0.377378 | 0.343387 | 0.373450 | 0.365942 |

At target 0.41, two splits are robust under small tolerances and none under larger ones. The coupled model admits one robust split, 0.75. Its independent bounding box admits none. The latter permits a joint low-efficiency and high-overhead corner that the coupling equation excludes. This sensitivity justifies recording joint feasibility when actual measurements are available. No parameter was inferred from measurements, and no experimental or R03 stage changed.
