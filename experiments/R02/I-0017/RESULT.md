# R02 · I-0017 · Gross work bound and its limit

The [frozen protocol](PROTOCOL.md) matched the rational comparator on all eight cases. Four of five predictions held. Maximum enclosure width was 8.673e−18 for gross work and 3.289e−17 for endpoint power margin. Floating results agreed within the frozen rounding allowance. Both exits were zero. [Capture manifest](runs/manifest.json).

| Hold / deadline | Base library maximum gross fraction | Added (1,2) gross fraction | Added module endpoint margin | Relaxed corner endpoint margin |
|---:|---:|---:|---:|---:|
| 1/4 | 0.492296 | 0.673402 | +0.057602 | +0.615203 |
| 1/2 | 0.383400 | 0.524446 | −0.286939 | −0.073877 |

The base library is excluded at both holds for any volume split or power sharing because its gross upper bound is below 0.5. At the shorter hold, the added module provides a full-service witness. The relaxed corner also passes as an isolated mathematical model. It is not a composition of the base modules.

The longer-hold gross prediction for the extended library failed. Its upper bound exceeds 0.5. Negative margins exclude the listed pure fixed-power routes there. This experiment's frozen gross criterion does not settle all mixtures of the extended library at the longer hold. A separate endpoint condition could address that question. No physical feasibility or stage acceptance follows.
