# I-0044 · Inventory of the Nebl constant-power measurement archive

Based on e67c6d8 and the public Mendeley Data listing for ptxpzt876r v1, DOI 10.17632/ptxpzt876r.1. The source labels the dataset CC BY NC 3.0. This inspection determines scope for noncommercial research and does not redistribute data.

Retrieve only Measurement Data.zip, file ID 8f031ea1-69f8-499c-b219-36d9ac9f0606, from the repository's listed public download URL. Permit the ordinary HTTPS repository download redirect, record the effective host without expiring query tokens, and cap the response at 10,418,367 bytes. Require exactly 10,418,366 bytes and the advertised SHA-256 8922a6f25ccd6d422e2c476dc5aaf3b8b4e98bee6cbb482d2432b1c00e812fa4 before parsing. Abort on hash, transport, size or archive error. One timeout recovery attempt is allowed. Do not fetch Figures.zip or extract entries.

Inspect only central directory paths, file types and declared sizes. Predict at least one path group describes a single-cell measurement series under an identifiable constant power value. The competing outcome is only figure data, aggregate metrics, uninformative paths, or a failed access check. Filename evidence is provisional until opened under another protocol. Inventory contains no raw observations and no validation of temperature, cutoff or operating power from bytes.

Use the Python standard library, no seed. Compare directory entry count with summary by suffix and check ZIP top-level paths for ambiguity. Record command, versions, estimated byte budget, actual bytes, exit and streams. Divulge filenames, size and aggregate metadata only. Hold the ZIP transiently in memory.

Run `python -B experiments/R03/I-0044/inventory.py` from the repository root with separate captured streams.
