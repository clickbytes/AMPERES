# I-0039 · Synthetic polarization branch verification

The protocol and inputs were frozen in 196d3fe. The Python 3.14.7 run exited zero. Analytic segment closure met the frozen 1e-8 J tolerance. Both initial conditions passed the RK4 comparison and the independent analytic decay-of-difference test. [Capture](runs/primary.stdout)

| RK4 maximum step | Worst ledger difference J | Worst state difference V | Worst numerical closure J |
|---|---:|---:|---:|
| 1 s | 6.189e-9 | 1.401e-11 | 4.028e-9 |
| 0.5 s | 3.845e-10 | 8.696e-13 | 2.514e-10 |

Halving the step reduced the worst ledger discrepancy by about 16. The exact and numeric cases retained zero work and zero polarization for the zero-duration plus zero-current control. Five invalid configurations were rejected. Both state histories were compared under identical forcing. Their initial voltage difference decayed according to the analytic prediction.

The algorithms integrate separately. The same operator implemented both, and checks of the voltage jump use the declared observation equation. This is a fixed-parameter, isothermal synthetic test. No measured curve, device performance, parameter calibration or R03 change follows.
