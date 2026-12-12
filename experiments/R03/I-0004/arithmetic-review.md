# I-0004 · Independent arithmetic review

**Pass for the frozen nominal calculations.** I screened REF-03 and had
no role in writing the arithmetic or capture scripts. I checked the
[protocol](PROTOCOL.md), [reference record](../../../data/reference.json),
[benchmark](../../../docs/BENCHMARK.md), [arithmetic](arithmetic.py),
[capture](capture.py) and archived outputs without rerunning the scripts.

The four pinned Git blob IDs match parent `8947254`. I recalculated the
seven SHA-256 values in [inputs.json](inputs.json), its hash in the
[manifest](runs/manifest.json) and the four stream hashes. All match.
The [first](runs/first.stdout) and [repeat](runs/repeat.stdout) outputs
are byte-identical. Both stderr files are empty and both exits are zero.
The manifest records the command, environment and UTC times at sealed
revision `b92d9c8ec295b4ab8d3651287813885f3d6dffaf`.

## Independent checks

| Quantity | Dimensional check | Archived decimal value, abbreviated | Benchmark and permitted half unit |
|---|---|---|---|
| Bounding cylinder | Radius 0.93 cm, height 6.52 cm, volume πr²h | 17.71590593 cm³ | 17.7159 ± 0.00005 cm³ |
| Nominal energy | 3 Ah × 3.6 V | 10.8 Wh | 10.8 ± 0.05 Wh |
| Nominal density | Divide energy by cylinder volume in litres | 609.6216611 Wh/L | 609.6 ± 0.05 Wh/L |
| Idealized electrode pair with active fraction | Each side must supply the same charge. For 1 Ah the two masses sum to (1/3862 + 1/200) kg. Divide 3.5 Wh by that sum and apply the 0.7 fraction. | 465.8739537 Wh/kg | 466 ± 0.5 Wh/kg |

The SI path converts Ah to C and uses 3600 J per Wh. Conversion from
J/m³ to Wh/L divides by 3,600,000. The paired-electrode inputs in mAh/g
have the same numerical values in Ah/kg. The index multiplier is i/100.
In order 100, 125, 150, 200, 300, 500 the nominal targets are 10.8,
13.5, 16.2, 21.6, 32.4 and 54 Wh. All six agree exactly in decimal with
the benchmark values at the indicated precision. The largest recorded
relative difference across all ten pairs is about 1.903 × 10⁻¹⁶ for
Wh/L, below 10⁻¹².

The sealed script distinguishes the **printed** cylinder value 17.7159
in the benchmark from the binary floating-point serialization
`17.715905929305578` in the reference record. The latter equals the direct
path and differs from the decimal path by about 2.64 × 10⁻¹⁵ cm³, within
the script's relative field tolerance. Its final digit would fail a
half-unit check if interpreted as a printed 15-place decimal. The passing
display check concerns the benchmark's four decimal places only.

Both paths share the input values and assumptions. Agreement verifies
arithmetic under those assumptions. It cannot validate the denominator
for an assembled regulated device or replace measured service data.
`matched_delivered_Wh` remains null. R03 still requires matched evidence.
