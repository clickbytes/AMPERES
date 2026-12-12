# R03 · I-0020 · HYDRA footer decoded

The [frozen decoder](PROTOCOL.md) completed under the file-read budget. One HTTP 206 response supplied the last 262144 bytes, matching S-0191. The original Zenodo API identified release 13318553 v1.0.0, licence CC BY 4.0, the file key, 2953732921-byte size and a published MD5. The MD5 was not verified against the complete file. The file response had no version validator.

The footer reports 17 fields and two row groups with 67108864 and 29923893 rows. Both report the target test ID and step-ID range 1–32. Those separate statistics admit the target predicate but do not establish joint presence, order or eligible samples. Seven projected compressed columns total 913881560 bytes. No data pages were decoded.

A separate reviewer checked seals, stream hashes, request scope and the arithmetic without re-decoding the file. See [decoder report](runs/decode.stdout) and [capture manifest](runs/manifest.json). Try bounded projected batch decoding only if an offline control shows it avoids fetching whole chunks. R03 remains blocked at 3/12.
