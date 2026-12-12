# R03 · I-0011 · Synthetic discharge controls passed

The [frozen retry](PROTOCOL.md) corrected the missing slope in the comparator fixture. Primary, capture and primary stdout were unchanged from I-0010. Both solvers exited zero. All eight classes, including zero-work starts and undefined invalid results, matched the frozen predictions.

| Metric | Maximum discrepancy between fine runs | Tolerance |
|---|---:|---:|
| Duration | 2.183e-6 s | 0.1 s |
| Output work | 4.692e-6 J | 0.5 J |
| State of charge at end | 6.024e-13 | 1e-5 |
| Used charge | 1.055e-8 C | 0.01 C |

The independent reviewer checked an analytic antiderivative with 55-digit Decimal arithmetic. Maximum timing discrepancies versus that reference were 2.155e-6 s for time integration and 2.836e-8 s for SOC quadrature. The maximum source ledger discrepancy across refinements was 7.449e-8 J. The device case allocates 38108.699 J at the cell terminal into 32664.599 J output, 3629.400 J conversion loss and 1814.700 J auxiliaries. Internal heat is accounted for upstream.

At the fold, primary refinement from 4 to 0.25 s changed timing by 8.872e-5 s, and comparator refinement from 128 to 256 intervals by 4.254e-7 s. These results establish agreement at the tested resolutions. Local event bounds do not establish global integration error. The fixtures omit a fold at startup. See [manifest](runs/manifest.json) and paired streams for recorded results.

The synthetic controls pass. R03 still requires measured matched trajectories, frozen empirical tolerances and held-out validation. Progress is 3/12.
