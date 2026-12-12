# I-0052 · Shared NASA retrieval for the I-0051 forecast

The I-0051 attempt failed before reading any archive body. Repeat its frozen specimen selection, forecast, analysis order and acceptance rule. Change transport only. Resolve the public NASA redirect once, retain its target only in memory, and verify one trailer and one directory against I-0046. Fetch only local headers and compressed entries for RW17, RW18 and RW19 in that order. Preserve the 32 MiB per-member limit and impose a combined 96 MiB transfer limit including metadata. Validate each member against local ZIP metadata and directory CRC as before.

Run `python -B experiments/R03/I-0052/shared_archive.py` from repository root with separate captured streams. Do not retry within the run. Make no substitutions. Report exits, ranges, byte counts and hashes. The temporary target and raw members remain out of the repository.
