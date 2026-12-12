# I-0050 · Second NASA specimen at nominal 15 W

The [protocol](PROTOCOL.md) was frozen in a996aa9. The pinned NASA catalogue and selected member passed the integrity checks. The first of 28 matching RW18 steps was step 7. It had 722 samples, increasing times and a maximum gap of 2.0 s. The programme-median criterion passed. [Capture](runs/primary.stdout)

| First reference step | RW17 | RW18 |
|---|---:|---:|
| Median measured power, W | 14.9994745 | 14.9994745 |
| Observed duration, s | 1537.02 | 1441.57 |
| Last measured voltage, V | 3.2 | 3.2 |
| Terminal work over observed time, Wh | 6.404004454 | 6.006334077 |

RW18's temperature column contains the same physically invalid value of approximately −4099.45 °C for every sample. The reason is unverified. Treat the temperature as unusable. Work integration shares one recorder and timebase. The two quadratures differ by approximately 0.000801 J for RW18. Both observed intervals start at relative time 0.04 s. This result is an electrical method control only. It cannot validate thermal predictions or the required R03 service.
