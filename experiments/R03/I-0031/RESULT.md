# I-0031 · Matched LG M50T catalogue paths

The protocol and implementation were frozen in a1162f3. The run exited zero. Both range hashes matched I-0030 and all 65,535 overlapping bytes agreed. The two ranges total 299,882 bytes. The entire ZIP was not verified.

All 17 cell groups have one labelled 0.1C discharge and one 0.5C discharge at RPT0. Each group also has two separately labelled GITT discharge exports, one for five pulses and one for 25. An exploratory post-run check incorrectly assumed one GITT export and failed. Checking the labels resolved that discrepancy and agrees with the two GITT programmes in the publisher's documented long test. The complete file paths are in [stdout](runs/primary.stdout). This verification is a same-operator review of the catalogue and metadata.

Experiment 1 cell D is a possible first specimen because the catalogue supplies all four paths and the publisher identifies D as belonging to the 25°C ageing group. The separately specified RPT conditions still need to be verified against the files. A separate protocol must select which programmes and specimens are used for estimation and held-out verification. No CSV was read and no parameters were fitted.
