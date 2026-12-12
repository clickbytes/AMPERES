# R01 · Source attribution cannot be read from total work alone

The [checker](check.py) matched [independent hand labels](expected.json) and every expected projection for all 18 synthetic histories. Both recorded runs had exit code 0, byte-identical stdout and empty stderr. The [four-family atlas](atlas.md) is a separate representation of incomplete literature evidence. No synthetic number was assigned to a real device.

## The counterexample

F01 and F02 both take 10 J at charge, store 5 J in each internal reservoir, and deliver 5 J to the terminal and 5 J to heat. The observable B occupancy follows 1, 1, 0, 0 through charge, hold, discharge and reset. The hidden transfer matrices in [the fixture derivation](fixture-design.md) differ by exchanging the two destinations.

| History | Immediate electrical source | Source of heat | Inference from the observed columns |
| --- | --- | --- | --- |
| F01 | Configuration | Mediator | Unknown |
| F02 | Mediator | Configuration | Unknown |

Any deterministic estimator given these same columns must return the same answer for both. It cannot be correct on both if forced to choose one source. This refutes uniqueness for the finite example. A measurement that independently resolves a branch current, or a separately justified intervention that isolates the paths, would add information absent from the construction. More training on the same observables cannot resolve this pair with certainty.

## Controls

| Outcome | Cases | What was verified |
| --- | --- | --- |
| Closed | F01–03, F07–08, F16–17 | Ambiguity, heat only, split delivery, zero flow, ordered transfers and reset overhead |
| External | F04–06 | Optical, mechanical or thermal input recorded separately |
| Unknown | F09 | Missing hold transfers remain unknown |
| Open | F10–11, F15 | Counter, gate or energy stock left unrestored |
| Invalid | F12–14, F18 | Impossible prefix, overdraft, broken pair balance or malformed flow |

These are ledger labels. In particular closure does not certify spontaneous feasibility, an elementary rate, the second law or a useful device. F16 shows why an immediate source need not be the original charging source. The projection groups only the supplied closed cases. A unique label within a group cannot establish general identifiability.

## Capture and review boundary

The checker author and reference author describe separate blind preparation under [the protocol](PROTOCOL.md). They shared its public requirements. The atlas author used the pinned records only. The coordinator fixed the program in 26b44d6 and sealed the [input digests](inputs.json) at 486f193 before execution. The authors were agents of the same model family. This tests deterministic accounting and a specific counterexample. It is not a blind test against new laboratory data.

Run `python check.py` from this directory for a fresh report. The [manifest](runs/manifest.json) records the first and repeat captures, command, environment and stream hashes. The wrapper ran via `python experiments/R01/I-0002/capture.py` from the repository root at 486f193. It refuses to overwrite a runs directory. Windows raw streams retain CRLF. Git whitespace checking used cr-at-eol for these files. Compare parsed JSON across platforms.

The next physical check must couple dimensions, stoichiometry, charge, thermodynamic work, rate assumptions and uncertainty. This pilot deliberately decoupled parent counts from energy stocks.
