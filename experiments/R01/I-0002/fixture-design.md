# I-0002 · Reference histories and hand-derived labels

The fixture author prepared [the inputs](fixtures.json) and [the expected values](expected.json) from [the frozen contract](PROTOCOL.md) at commit `1019bcf756c20886c98ae22a38b2b118b3275776`. The author did not inspect the checker or atlas and ran no analysis. These are synthetic inputs for testing a representation. No quantity is fitted to a literature example.

The token pairs are independent bookkeeping categories. All cases start with one each of A, M, R and G, except F07 which starts with two each of A and R and one each of M and G. All other token counts and both internal energy stocks start at zero. Energy values below are in J. For the expected observation, record the resulting B count and then terminal input, terminal output and heat output **separately** for each phase. Internal transfers and external non-terminal inputs are absent from this projection.

## The ambiguous pair

F01 and F02 both move A, M and R into B, N and S on charge, move G to H during the hold, restore A and M on discharge, and restore R and G at reset. Each reservoir starts discharge with 5 J and finishes with zero. Only the pairing of the two sources with the two sinks differs.

| History | Config → terminal | Config → heat | Mediator → terminal | Mediator → heat |
| --- | ---: | ---: | ---: | ---: |
| F01 | 5 | 0 | 0 | 5 |
| F02 | 0 | 5 | 5 | 0 |

Both therefore predict B counts of 1, 1, 0, 0 and the same 10 J terminal input on charge, 5 J electrical output and 5 J heat output on discharge. Every other observed transfer is zero. Even the internal stock totals at the phase boundaries coincide. The immediate terminal source differs between the two histories. The observation-only comparator must abstain on both. This construction presupposes the internal routing in each witness and does not provide a way to measure it.

## Controls and individual faults

| ID | Derivation of the expected entry |
| --- | --- |
| F03 | All 7 J of electrical input leave as heat. B returns to zero without supplying terminal work. Heat is a sink only. |
| F04 | Light supplies 8 J. Heat receives 1 J on hold and 5 J on discharge. The remaining 2 J reach the terminal from config. |
| F05 | Mechanical input of 4 J and electrical input of 1 J fund 3 J to the terminal and 2 J to heat via the mediator. B stays zero. |
| F06 | Heat input of 9 J is external even though 7 J later return to heat. Only the latter enters the heat-output column. Config supplies 2 J to the terminal. No thermal feasibility is implied. |
| F07 | Two B tokens persist through hold. The 9 J config stock loses 2 J during hold. Its remaining 7 J plus 2 J from the mediator reach the terminal. The mediator's final 1 J goes to heat. The label lists both sources in sorted order. |
| F08 | Empty transfer lists and unchanged tokens establish a closed zero-flow control, with no terminal source. |
| F09 | F08 with the hold record missing. Even unchanged tokens cannot certify zero transfer. |
| F10 | F01 without the counter reset. S remains in place of R. |
| F11 | F01 without the gate reset. H remains in place of G. |
| F12 | The initial B count is zero. A later inverse step cannot supply the reactant at charge time. |
| F13 | The mediator starts discharge empty. Its first outgoing 4 J precede the matching credit. Netting the phase would conceal this overdraft. |
| F14 | The exchange A → N preserves the overall token count but changes pair totals A+B and M+N from 1,1 to 0,2. Reversing the exchange later does not repair the forbidden intermediate state. |
| F15 | F03 with only 6 J released to heat. All tokens return yet 1 J remains in config. |
| F16 | Reversing F13's transfer order funds the mediator first. Config supplies the initial 4 J internally, but only the mediator passes energy to the terminal. |
| F17 | Of 6 J initially in config, 1 J moves internally on hold. Config delivers 2 J and 3 J during discharge, giving one source and 5 J total. Reset adds 1 J from the terminal to the mediator and sends both remaining joules to heat. |
| F18 | F08 with an explicit zero-valued transfer. The schema requires positive transfer amounts. The empty list in F08 is the valid encoding of no transfer. |

Exogenous supply in F04–F06 determines the external classification even when electrical input is also present. The reference leaves the observation null and the source unknown whenever a required entry is missing, a step is invalid or an inventory or stock remains unrestored.
