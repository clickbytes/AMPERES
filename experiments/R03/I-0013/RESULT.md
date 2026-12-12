# R03 · I-0013 · Identical current traces, different power predictions

Both sealed implementations passed the [protocol](PROTOCOL.md) and agreed with a third reviewer's high-precision calculation. At 0.60 A the 101 evaluation states had equal loaded voltage and time to the prescribed tolerances. An increase δ in resistance and an increase 0.60δ in open-circuit voltage preserve the entire observed trajectory in this model.

| Route | Cutoff state at 2.16 W | Duration | Output work |
|---|---:|---:|---:|
| A | 1/75 | 17035.222906 s | 36796.081477 J |
| B | 2/75 | 16820.569359 s | 36332.429816 J |

The difference is 214.653547 s and 463.651661 J. Timing and energy describe the same difference under fixed output power. Independent methods differed by at most 1.43e-10 s and 2.92e-10 J. The [capture manifest](runs/manifest.json) records zero exits.

At z=0.5 a 1.20 A observation separates the two model predictions by 0.06 V. A midpoint measurement is inconsistent with either narrow ±0.01 V band. With ±0.04 V the midpoint admits both models. The overlap is [3.35, 3.37] V. Two exact same-state measurements recover local U and R under the stated assumptions. They do not identify arbitrary SOC-dependent maps or polarization effects.

The review detected a checkout attribute conflict with the sealed LF protocol bytes. The local attribute was corrected without changing any input seal. The result supports test design, not empirical transfer accuracy. R03 remains blocked at 3/12 accepted stages.
