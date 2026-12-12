# I-0037 · Retry with explicit GITT member selection

Re-execute [I-0036](../I-0036/PROTOCOL.md) with its original scientific rules and unchanged model code. I-0036 stopped at the decoded-file hash check before fitting. This retry replaces the entry dispatch only. Use I-0035's exact member path and hashes, the I-0032 byte limits, and the same catalogue integrity checks. Require the exact name before any local entry range request. Use the same chronology and eligibility rules.

Run `python -B experiments/R03/I-0037/retry.py` from the repository root with separate captured streams. No fallback path, no change to scoring, no refit after assessment. Repeat the analytic fixture before file retrieval. Report input checks and preserve failures.
