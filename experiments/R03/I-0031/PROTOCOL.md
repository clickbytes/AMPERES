# I-0031 · Matched LG M50T RPT filenames

Parent fbc25f4. Follow [I-0030](../I-0030/RESULT.md). Outside acceptance for R03. Predict at least one experiment and cell can be matched across a C/10 discharge, C/2 discharge and GITT discharge at RPT0 using directory names alone. The contrary result is an incomplete or ambiguous filename mapping.

Retrieve only the two exact I-0030 ranges from the version-specific Zenodo file. Use the same HTTP and 4 MiB bounds and record response hashes before inspection. Require the total length 850389987, both prior range hashes and equality of all shared bytes in the two responses. Fail on disagreement. This verifies repeatability of the observed directory byte ranges. Whole ZIP identity remains unknown. No data entries or physical observations will be read.

Group by literal experiment number, cell label and test number encoded in path or filename. Accept RPT0 only. Match C/10 and C/2 by their 0.1C and 0.5C discharge labels and exclude charge. Recognize GITT separately by its GITT label and the discharge direction if present. If direction is missing, keep the match provisional. Report all candidates and the full filenames. A missing label or unresolved conflicting match stays unresolved. Preserve the known faulty experiment 5 cell A RPT4 separately as an archival path check. Do not select any sample using measured values.

Use Python standard library, no seed. Compare inferred counts with the I-0030 aggregate and independently review matched literal path components against the publisher's documented long test. Record failures, output, input hashes, commands and review limits. Open a separate protocol to read any CSV content.

Run `python -B experiments/R03/I-0031/match_directory.py` from the repository root with separate captured streams.
