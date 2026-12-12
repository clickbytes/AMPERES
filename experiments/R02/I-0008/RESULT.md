# R02 · I-0008 · Two-load identifiability

The [frozen protocol](PROTOCOL.md) passed 16 interior cases and four no-start controls. The 12 predicted contrasts and eight parameter recoveries passed. At 2.16 W modes A and B have identical delivery. At 1.08 W mode A lasts 900 s longer at either hold duration. Mode N matches passive at 2.16 W and falls short by 1800 s at 1.08 W. These are computations for an ideal rate ceiling with assigned costs and rates.

With known initial stock and hold loss, write y = W0 exp(−kh) − Pt. Its affine slope is 1/(gk) and its intercept is c W0. Two distinct loads with positive observed duration separate these terms when parameters are invariant across loads. At the constructed midpoint observation with radius 500 s, both A and B remain admissible. A and B prediction bands overlap by 100 s at half power. An exact observation at half power selects one of the two.

Two agents sealed independently written implementations in 27b5265 before execution. Both exited 0 with empty stderr. The [capture manifest](runs/manifest.json) records maximum method disagreement of 6.55e−9 s and 1.42e−8 J. A third reviewer checked each result independently with 50-digit Decimal arithmetic, checked containment in the event brackets and confirmed all abstentions. Review detected checkout newline sensitivity in the byte seal. Local attributes preserve the observed protocol CRLF and script LF for future checkouts.

I-0007 was superseded before execution because the intended no-start load allowed B to start. I-0008 increased the control load from 4P0 to 8P0. The comparison verifies the formulas and event calculation under this model. R03 remains blocked and scientific stage progress is 3/12.
