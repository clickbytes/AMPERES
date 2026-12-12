# I-0053 · Loaded voltage-map transfer on NASA RW20

The [protocol](PROTOCOL.md) was frozen at ad6370a. The run exited zero. RW17 calibration selected 0.100 Ω, the upper limit of the declared grid. The parameter and both predicted times were logged before reading the RW20 power-step voltage and current for analysis. As declared, the file was deserialized together. [Capture](runs/primary.stdout)

The finer grid predicted 1517.837 s to 3.2 V. The two integration resolutions differed by about 0.0000015 s. RW20's first labelled step actually lasted 1496.70 s. The measured median of 14.999467 W met the power criterion. The model's absolute error was 21.137 s versus 40.320 s for the RW17 baseline. The 19.183 s reduction passed the prespecified 10 s criterion.

The grid-edge fit does not identify a physical series resistance. The measured temperature channel spans 29.826–52.826 °C, while the model has no thermal state. This one held-out comparison shares a laboratory and test programme. It is not a direct comparison with I-0052, which used a different held-out specimen and prediction rule. R03 at 2.16 W is unaffected.
