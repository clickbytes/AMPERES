# R03 · I-0010 · Failed solver comparison

The [frozen protocol](PROTOCOL.md) was executed after sealing both implementations in 7b709af. Primary exited 0. Repeat exited 1 before emitting a report because the infeasible-case fixture tuple omitted one argument. Two-solver agreement is unverified. The [manifest](runs/manifest.json) and [exception](runs/repeat.stderr) preserve the failure. No acceptance. [I-0011](../I-0011/PROTOCOL.md) repeats the original controls after correcting the tuple.
