# I-0003 · Capture and numerical review

**Disposition — pass for the frozen pilot.** I authored the analytic method.
I first saw the other scripts and results after sealing and execution. This
review independently checks the numerical method, controls and archive. My
own proof needs a separate reviewer. I inspected the recorded bytes and
compared the parsed rows and diagnostics with a read-only script that
imported no project modules. I did not rerun the solvers.

## Preservation

The [protocol](PROTOCOL.md) matches 4d7353d. All nine SHA-256 digests in
[inputs.json](inputs.json) and the seal digest in the [manifest](runs/manifest.json)
match the files and revision 4979bd9. I checked every archived file against
82dccf2, all twelve stream hashes against the manifest and each stream
byte-for-byte against its repeat. All six exits were zero. The Windows
AMD64 and Python 3.14.7 environment, command and UTC start times are recorded.
Both control stderr files are empty. All four solver stderr files contain
twelve case diagnostics apiece.

[capture.py](capture.py) checks committed bytes, refuses overwrite, captures
binary streams separately and records both passes. [compare.py](compare.py)
uses the prescribed analytic denominators, limits and verdicts. It relies on
solver exits for convergence and on the controls script for coverage. I also
checked the diagnostic rows and individual control IDs directly.

## Numerical method and convergence

[numeric.py](numeric.py) searches the original objective without using the
analytic optimum. Strict log concavity of the positive gross fraction gives
one peak. A downward comparison brackets it from above. After golden-section
contraction, the midpoint must exceed both widened endpoints. This checks
containment even after near-ties. Multiplying the larger retention and
release factors from opposite ends gives a valid upper envelope in exact
arithmetic. The Decimal pad is a numerical safeguard. Neither implementation
provides a directed-rounding certificate.

Every recorded gain bracket separated the target using the method's own sign
tests. Relative widths met the analytic and numerical limits of 1e-13 and
1e-12 respectively. Analytic bisection took 43–44 cuts after 5–17 doublings.
The numerical gain search reported 40 iterations throughout. Its tied and
selected rate searches took 73–74 and 76–79 cuts respectively. Both peak
envelopes in every row had width at most 1e-12. The selected peak brackets
lay strictly inside the installed intervals. At higher cost, the smaller of
the two recorded endpoint values reproduced each numerical minimum.

Both tables contain the complete ordered grid with finite fields, positive
rates and gains above unity. My largest discrepancies reproduce the manifest
to the precision shown below.

| Quantity | Observed maximum | Frozen limit |
| --- | ---: | ---: |
| Passive absolute difference | 2.78e-17 | 1e-9 |
| Net and high absolute difference, each | 5.23e-14 | 1e-9 |
| Low absolute difference | 5.26e-14 | 1e-9 |
| Gain relative difference | 4.90e-13 | 1e-7 |
| Rate relative difference | 3.61e-13 | 1e-5 |
| Absolute net deviation from target across both tables | 6.02e-14 | 1e-9 |

## Judgments and scope

All 18 [control judgments](control-design.md) match. I checked that W alone
has the wrong time exponent, the two mutations separately violate core and
charge conservation, 11 J exceeds the 10 J work cap and the same output in
the cycle gives −1 J dissipation. The prescribed coefficient ratio is 1/2
and reusing an hourly rate per second multiplies exposure by 3600.
Accordingly D2, M2, C3, G3, S3, K2 and U2 are false. The remaining cases
are true, including both equality limits.

Every uncertainty verdict is **unresolved**. The highs equal nominal net
within each reported row and the lows span approximately 0.787697–0.788867.
This follows from the design of the challenge. At the exact minimum gain
the nominal optimum reaches the target, while the same rate at an extra
cost of 0.01 already falls below it. A converged search can therefore
return an unresolved service verdict.

For tied rates and any hold ratio at least one, setting `u = exp(-k d)`
gives gross delivery at most `u (1-u) <= 1/4`. This inequality covers the
continuum. Numerical agreement checks the twelve specified examples and
the inversion. Only zero-cost tied rows represent the passive comparator.
No inference about achievable switching rates, charging efficiency or
unrestricted materials follows.
