# I-0035 · Observed pulse-rest voltage evolution

The [protocol](PROTOCOL.md) was frozen in a5de159. The run exited zero and checked one decoded export from experiment 1 cell D RPT0. Four HTTP 206 responses transferred 2,762,888 bytes. The local ZIP checks, pinned directory and overlap checks passed. The [capture](runs/primary.stdout) records member SHA-256, all segment outcomes and ranges. No raw CSV was persisted.

The export contained 181,591 rows. Both segment methods agreed. All 25 rests satisfied the time-window criteria. Late-minus-early resting voltage had a median of 44.794 mV and ranged from 26.994 to 165.787 mV. This passes the prespecified 5 mV median and three-rest feasibility thresholds. Sampled voltage recovery between the last loaded record and first resting record was 65.685–95.023 mV, across gaps of 0.072–0.082 s. No instantaneous resistance was estimated.

Late window temperatures were lower by 0.851–3.977 °C. Rest current was bounded by the chosen classification threshold, with temperature evolution also present. The observed recovery motivates testing a dynamic voltage model. This run does not identify a relaxation timescale, attribute the changes to one mechanism or separate the thermal contribution. The recordings come from one cell and station. R03 acceptance is unaffected.
