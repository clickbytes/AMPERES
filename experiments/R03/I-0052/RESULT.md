# I-0052 · Prior capacity did not improve the RW19 forecast

The [retry](PROTOCOL.md) was frozen at eae26fc. The shared acquisition matched both prior member hashes and decoded RW19 from the same verified ZIP. The run exited zero. The prospective forecast was emitted before inspecting the measured RW19 power-step vectors. MAT deserialization loaded the file together, so this is analysis separation rather than data isolation. [Capture](runs/primary.stdout)

| Cell | Prior measured charge, Ah | Baseline forecast, s | Charge-scaled forecast, s | Observed 15 W interval, s | Absolute error reduction, s |
|---|---:|---:|---:|---:|---:|
| RW17, baseline | 2.131263 | 1537.02 | 1537.02 | 1537.02 | 0.00 |
| RW18, retrospective | 2.120723 | 1537.02 | 1529.42 | 1441.57 | +7.60 |
| RW19, held out | 2.132017 | 1537.02 | 1537.56 | 1517.42 | −0.54 |

RW19 did not meet the predicted reduction of at least 10 s. Its error rose from 19.60 to 20.14 s. The median observed terminal power was 14.999414 W, with 760 samples and a final 3.2 V. Work was 6.322337 Wh over the recorded interval. Its recorded temperature ranged from 27.459 to 50.335 °C. These observations do not identify the cause of the duration difference.

An earlier nominal 1 A discharge capacity does not support proportional duration transfer in this pair. Keep the unscaled baseline and report conditioning, thermal state and voltage trajectory as unresolved explanatory variables. RW18 remains retrospective and its temperature channel remains unusable. This is outside the R03 matched-service gate.
