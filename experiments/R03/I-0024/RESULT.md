# R03 · I-0024 · Recorder work-channel consistency

The [frozen check](PROTOCOL.md) resolved both step-31 windows. Original lengths, row offsets and clocks match I-0021. Each interval has 2889 records spanning 2888 s. The selected power readings are all negative and recorded energy decreases at each interval.

| First row | UTC-based work, Wh | Change in recorded energy, Wh | Relative magnitude difference |
|---:|---:|---:|---:|
| 349496 | −2.559672314 | −2.559673056 | 2.897e−7 |
| 356931 | −2.559703638 | −2.559703889 | 9.792e−8 |

Both predictions passed. Maximum difference across clocks or quadrature methods was 4.44e−16 Wh. Both methods scored the same temporary witness and used the same PyArrow decoder. The witness omits specimen and step fields. Identity and row offsets were checked by the primary selector and corroborated with I-0021, while repeat independently checked sample clocks and calculations. The witness was discarded.

Independent review verified all seals and streams, 30 bounded HTTP 206 requests with 8365560 received bytes, and identity of the pinned suffix. Planned endpoints come from I-0021 and are inside the observed step. This is consistency among recorded quantities from one recorder at two intervals of one specimen. It does not identify sensor error, independently establish work or qualify the reference. [Capture manifest](runs/manifest.json). T-0004 and Q-0006 remain open.
