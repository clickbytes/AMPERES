# I-0046 · NASA exact ZIP trailer retry

Follow I-0045 and retain its prediction, NASA URL, known length, ETag, redirect constraints and byte budget. The preceding run stopped with a transport error before obtaining the suffix. This retry first requests only the final 22 bytes, sufficient for a standard ZIP end record without comment. Unsupported comment or ZIP64 is an explicit failure for this iteration. If the record validates, request the complete central directory range and inventory filenames as in I-0045. Do not fetch any entries. No further retry within this run. Keep both attempt outcomes.

Run `python -B experiments/R03/I-0046/short_trailer.py` from the repository root with separate captured streams.
