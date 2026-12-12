# I-0041 · Synthetic integration overhead

The [protocol](PROTOCOL.md) was frozen at 61ac582. The computations and RK4 comparisons completed. The program exited 1 because the positive mild-overhead prediction failed. The complete [capture](runs/primary.stdout) preserves this failure. All pure controls and all severe-overhead mixes failed as predicted.

| Low-ceiling fraction | Maximum normalized ideal duty |
|---:|---:|
| 0 | 0.408000 |
| 0.25 | 0.421854 |
| 0.50 | 0.435709 |
| 0.75 | 0.442581 |
| 1 | 0.400000 |

At least one mixed split met duty 0.41 in seven of the 48 overhead tuples. Under the mild tuple of 5% volume overhead, 95% efficiency and 0.01 upstream auxiliary draw, even the best tested split delivers at most about 0.38993 external power. No mild split beat the ideal pure maximum of 0.408. The result is a sensitivity estimate for the stated synthetic library. The grid counts are not probabilities, no continuous fraction optimum was established and none of these numbers are measurements of actual hardware.
