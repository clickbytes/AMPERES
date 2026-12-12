# I-0049 · Measured NASA RW17 reference discharge

The [retry](PROTOCOL.md) was frozen in a631fef. It retrieved 16,571,218 bytes across four checked responses, passed the pinned ZIP directory and selected-member CRC checks, and exited zero. The [capture](runs/primary.stdout) identifies the decoded member hash and software versions. The temporary public redirect target and raw observations were not retained.

The first of 29 labelled steps is step 7. It contains 770 samples over 1,537.02 s, with no duplicate or decreasing adjacent timestamps and a maximum gap of 2.0 s. Measured terminal power was 14.993796–15.004194 W, median 14.9994745 W, within the prespecified 0.75 W median criterion. Voltage ended at 3.2 V. Current was positive, from 3.864 to 4.687 A. The recorded temperature channel ranged from 25.458 to 49.992 °C. These readings do not establish ambient temperature.

Trapezoidal work was 23,054.416034 J or 6.404004454 Wh. Integrating the product of piecewise-linear voltage and current yielded 23,054.416797 J, a difference of 0.000763 J. Both methods share the recorder and timebase. This comparison checks numerical integration choices, without establishing instrument accuracy or independently metered work. The observed interval starts at relative time 0.04 s. The result is a measured method control at 15 W, not the matched 2.16 W service required by R03.
