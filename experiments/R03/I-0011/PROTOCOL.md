# R03 · I-0011 · Frozen retry of discharge solver controls

2026-12-12 UTC. Reproduce [I-0010](../I-0010/PROTOCOL.md) with its original cases, thresholds and both methods. In the repeat implementation correct only the infeasible tuple to U=2.5+0z V, R=1 Ω, Vmin=1 V, η=1 and auxiliary load=0 W. The original implementation raised TypeError for its five-element tuple. Preserve original streams and failure.

Copy the sealed original primary and capture files without changes. Copy repeat and correct the one tuple. Seal protocol and all implementations before rerun. Predict class infeasible at onset because D<0 and otherwise inherit all original predictions. Run both implementations and record results, including the original refinement metadata for comparison. No empirical R03 qualification.
