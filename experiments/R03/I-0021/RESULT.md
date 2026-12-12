# R03 · I-0021 · Bounded HYDRA sample recovered

The [frozen decode](PROTOCOL.md) recovered 16383 selected samples in group zero, rows 345852–362234 inclusive. One preceding row filled the 16384-row witness budget. The trailing cycle-2 step-29 fragment is right-censored. Both programs exited zero. Scope was 40 successful HTTP 206 requests with 8705432 bytes total. The pinned suffix matched. No original measurement rows were committed.

The primary and separate rational-arithmetic analysis agreed on all 18 run divisions, identity/order/timing fields and 270 null-mask hashes. All 252 comparisons of numerical summaries passed, with maximum scaled difference 2.221e−16. The same PyArrow decoder provided the temporary witness to both analyses. The second analyst also authored the range reader. The temporary body was discarded after both analyses. [Capture manifest](runs/manifest.json) records its digest and stream digests.

The two long step-31 runs each have 2889 readings at 1 s intervals. Each is preceded by a same-UTC singleton with StepTime=0, retained as its own run. Mean powers are −3.190727 W and −3.190766 W in the recorded sign convention. Long-run temperature-channel intervals are 22.5–23.4 °C and 22.6–23.4 °C. These readings do not establish ambient temperature. Recorded power agrees with VI to floating-point rounding in these runs, which does not establish a separately calibrated power channel.

The observed step-31 plateaus and documented 0.25P label form a concrete method lead. Exact watt normalization, the significance of the endpoint, verified ambient and matched-device service remain unresolved. Do not equate observed power with the programmed setpoint or declare A/B. R03 remains blocked at 3/12.
