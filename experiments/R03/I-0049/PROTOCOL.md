# I-0049 · Retry RW17 with one public download redirect

Follow I-0048 unchanged for specimen, label, measurements and prediction threshold. Resolve the public NASA redirect on the first byte range and retain its target only in memory. Use the same HTTPS host and ETag, archive size, pinned directory hashes, member CRC, transfer and inflation limits. A redirect on any later request is rejected. Capture only the effective hostname, sanitized errors and range metadata. Do not retain response URLs or raw observations. Run the existing synthetic integration check and reuse the I-0048 measurement decoder and metrics.

Run `python -B experiments/R03/I-0049/retry.py` from the repository root with separate captured streams.
