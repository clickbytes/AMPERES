# R02 control judgments before execution

The independent controls author used the [frozen protocol](PROTOCOL.md) at 4d7353d and the [pinned physical conventions](../../../docs/PHYSICS.md). I have seen neither optimization implementation, derivation nor output. These are synthetic inputs and predictions for [controls.py](controls.py). The coordinator will seal them before any run.

Each judgment concerns only the stated predicate. A violating example must return false. The suite passes only if every actual Boolean matches its prediction. All comparisons are exact except the rate ratio, where absolute error at most 1e-12 allows floating-point roundoff.

| IDs in order | Inputs in order | Expected in order |
| --- | --- | --- |
| D1, D2 | W × s, W alone as energy | true, false |
| M1, M2, M3 | Conserved cores for base, changed core, changed charge | true, false, true |
| C1, C2, C3 | Conserved charge for the same three reactions | true, true, false |
| G1, G2, G3 | Terminal output 7, 8, 9 J with 2 J other useful output and ΔG = −10 J | true, true, false |
| S1, S2, S3 | Total output 9, 10, 11 J for 10 J cycle work input | true, true, false |
| K1, K2 | Forward and reverse coefficients (1, 2), (2, 1) in a common unit | true, false |
| U1, U2 | One hour at 1 per hour compared with 3600 s at 1/3600 per second, then at 1 per second | true, false |

## Independent hand checks

- D compares SI exponents in mass, length, time order. Power has time exponent −3. Multiplication by duration gives −2 for energy.
- M and C use X + Y⁺ ⇌ X⁺ + Y. X loses one electron and Y⁺ gains it. The electron cancels internally. Replacing the product Y by X preserves total charge +1 but takes the two distinct core counts from (1,1) to (2,0). Replacing product X⁺ by X instead preserves the cores but leaves zero product charge. The opposite direction reverses the residuals and preserves each judgment.
- G uses the total Gibbs change of a closed discharge at fixed temperature and pressure, without other work inputs. Sum all useful nonexpansion outputs. The three totals of 9, 10 and 11 J straddle the reversible ceiling of 10 J.
- S restores the complete device and has one heat bath and no other resources. Charging supplies 8 J and controls supply 2 J. By the first law net heat sent to the bath equals work in minus work out. This also equals bath temperature times total entropy production. The predictions are +1, 0 and −1 J of dissipation. Zero is the reversible limit.
- K takes the prescribed gap as a standard molar free energy difference, ΔG°/(RT) = ln 2. Equal standard-state factors give a forward/reverse **coefficient** ratio of exp(−ln 2) = 1/2. At equilibrium the product activity factor is half the reactant factor so the **fluxes** are equal. A reversed coefficient ratio violates this balance. This check imposes no equilibrium interpretation on the switched delivery multiplier.
- U compares the exact dimensionless rate × duration in each representation. It should equal one in both units. Reusing the hourly number as a per-second rate gives 3600 instead.

These controls test necessary conditions separately. They do not prove that the numerical optimization applies them internally or that a physical device can attain the assumed rates and costs.
