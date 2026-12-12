# R00 · Independent review of patent lane B

2026-12-12 UTC · Reviewer role: independent repeat agent, following the [frozen protocol](FROZEN.md). I recorded the [repeat](repeat/hits.csv) before reading [primary hits](B/hits.csv), [records](B/sources.md), [notes](B/notes.md) and [comparison](B/comparison.csv). This is a second retrieval and assessment using the same index and model family. It is not independent human, legal or experimental validation.

**Disposition.** Retain the patent evidence with the qualifications below. The examined claims support earlier work on redox mediation, regeneration, photocharging and heat-triggered isomers. No examined claim or example settles an incremental gain in useful electrical work from a separately controlled isomer path after electrical recharge and complete reset under matched service. Restrict any surviving question to that comparison. The patent review alone cannot decide the full R00 gate.

## Frozen-query crosswalk

The 15 primary and 15 repeat URLs overlap in 14 of 16 unique publications. Ten ranks agree exactly. B1 and B3 reproduce at all five positions. B2 shares four publications but none at the original rank. Every frozen hit in both searches had accessible claims. Ranks and decisions remain as recorded.

| Primary row | Primary record | Publication | Repeat row | Repeat decision |
| --- | --- | --- | --- | --- |
| B1 #1 | S-0037 | US9728814B2 | B1 #1 | X12 |
| B1 #2 | S-0038 | US9312522B2 | B1 #2 | X13 |
| B1 #3 | S-0039 | US20200076006A1 | B1 #3 | X14 |
| B1 #4 | S-0040 | US5436087A | B1 #4 | X15 |
| B1 #5 | S-0041 | US20240136561A1 | B1 #5 | X16 |
| B2 #1 | S-0042 | EP3577707A1 | — | Outside repeat top five |
| B2 #2 | S-0043 | US10700386B2 | B2 #3 | Excluded circuit switch |
| B2 #3 | S-0044 | RU2768263C1 | B2 #1 | Excluded circuit switch |
| B2 #4 | S-0045 | US20250030016A1 | B2 #2 | X17 |
| B2 #5 | S-0045 | CA3238659A1 | B2 #4 | X17 |
| B3 #1 | S-0046 | US20190020043A1 | B3 #1 | X18 |
| B3 #2 | S-0047 | US20190020031A1 | B3 #2 | X19 |
| B3 #3 | S-0048 | US20240363880A1 | B3 #3 | X20 |
| B3 #4 | S-0049 | JP2024061286A | B3 #4 | X21 |
| B3 #5 | S-0049 | JP7915953B2 | B3 #5 | X21 |
| — | Same family as S-0045 | [EP4434102A1](https://patents.google.com/patent/EP4434102A1/en) | B2 #5 | X17 |

### Screening disagreements and family links

The narrower repeat excludes circuit switches S-0043 and S-0044 under the unrelated-switching rule. The primary review retains them and S-0042 as accounting contrasts. Keep the primary rows for traceability, outside counts of molecular precedents. [EP3577707A1](https://patents.google.com/patent/EP3577707A1/en) claim 1 independently confirms a shunt arrangement. The EP and US shunt records list US201762452636P in common but have different displayed priority dates. The repeat-only EP4434102A1 shares EP21208274.7 and PCT/EP2022/082004 with S-0045. Neither retrieval difference introduces a distinct mechanism.

The primary set has 13 displayed family IDs. S-0037–0039 share US201361763925P, and S-0042–0043 share the provisional above. Combining these dependencies leaves ten linked groups. Excluding the shunt cluster and S-0044 leaves eight, the same count as the [repeat assessment](repeat/notes.md). These are evidence groups only. S-0046 and S-0047 share a title and date but have separate priority applications JP2017-137318 and JP2017-137308. Their electrical mechanisms are closely related. Do not count them as independent measurements.

## Claim and measurement checks

- **Intermetallic cells.** S-0038 claim 13 places a limit on the ratio of external area to volume, in inverse metres. S-0039 application claim 1 includes capacity retention. Its separate claim 5 covers temperature feedback controlling electrical input. Do not combine independent claims into one demonstrated embodiment. [US11387497B2](https://patents.google.com/patent/US11387497B2/en) grant claim 1 differs from the application and includes thermal management and insulation.
- **Regeneration.** S-0040 claim 1 involves intermittent charging during idle periods. S-0041 claims 1 and 15 distinguish a restoration method and an apparatus with a third electrode. Dependent claim 25 adds mediators. Paragraph [0114] compares approximately 98 and 108 C before and after the intervention. These are quantities of charge. I qualify the wording in my [X16 record](repeat/sources.md) about pulse work. Treat the signed pulse energy as **unknown** until voltage and current histories with common polarity and system boundary are available. An electric pulse does not by itself establish the sign of energy at the whole-system port.
- **Boundary and circulation.** S-0045 US claims 16–17 describe oxygen coupling and charged-electrolyte replenishment options. Retaining those options does not demonstrate closed operation. S-0046 claim 11 depends on claim 2. The separate container is a specific implementation of claim 1's circulation concept. S-0047 paragraph [0019] describes two-step transfer. The [later grant](https://patents.google.com/patent/US10629910B2/en) further limits the mediator formula in claim 1. S-0049's Japanese grant adds a common electrolyte condition to the first translated claim.
- **Potential alignment.** S-0048 claim 3 sets the threshold used by claim 1 at 50 mV. Table 1 gives discharge/charge ratios of 0.786/0.857 and 0.386/0.386 at 1 and 3 mol/L. The rounded 92% and 100% are consistent with the table. The higher ratio coincides with less charge discharged. No time-resolved signed electrical energy is implied by these ratios.
- **Diazene redox.** S-0055 paragraph [0108] supports a first-cycle charge ratio of 17.8/25.0 = 0.712 on the reported mass basis. Paragraph [0064] defines the volumetric basis using electrolyte. Claim 2 specifies an E compound. A specified configuration and electrical cycling do not isolate an isomerization contribution to net delivery. This is a material comparator, not evidence for the entire proposed device.
- **Stronger challenge than the S-0077 abstract alone.** In [WO2026027678A1](https://patents.google.com/patent/WO2026027678A1/en), dependent claims 4 and 12 explicitly address a switch or electrical load, and claims 65–66 describe photochargeable batteries. The description reports electrical discharge after optical charging, including paragraphs [00265] and [00310], Figs. 30 and 59. Keep this as a light-input electrical-discharge precedent. It rules out claiming that stored photocarriers and electrical delivery together are new. The inspected passages do not demonstrate matched electrical-only recharge, isomer storage and full reservoir reset.
- **Separate conversion paths.** S-0078 claim 1C explicitly delivers electricity to a load, but the regeneration cycle uses solar and oxygen ports. S-0051 claims 1, 3 and 12 describe thermal release and downstream conversion. S-0056 grant claims 7–8 couple triggered return to heat. S-0081 claims 54 and 55 attach storage duration and molar release to different dependencies. These records cannot be combined into one direct electrical cycle.

The strongest opposing scholarly result in this repeat remains X05, an electrically cycled, mediator-assisted bond-cleavage case. It already challenges a generic mediated-recovery claim. Its reaction class and changing electroactive inventory leave the narrower paired comparison unresolved. The patent extracts do not resolve that confounding.

## Reproducibility and residual risk

I matched all 34 included B records to the lane comparison and checked the 37 linked Google Patents publications, including multiple versions. For every publication I re-read the HTML via Python urllib and BeautifulSoup. All had nonempty claim text and matching application, displayed priority date, publication date and family ID. I checked selected claim passages, descriptions and quantities, with particular attention to the cases above. The evidence level is extract. This does not constitute a complete claim construction or verification of translated chemical formulas.

On the first bulk reread, 32 of 37 raw response SHA-256 values reproduced the [recorded digests](B/notes.md). For the five exceptions, two further retrievals each gave identical **normalized claim text** within that pair despite changing HTML hashes. Normalization uses BeautifulSoup with html.parser, joins stripped strings in the first element with itemprop=claims using spaces, collapses whitespace with split and join, then hashes UTF-8 bytes. The table gives first reread raw HTML hashes and the follow-up claim hashes. The original HTML was not retained, so exact source equivalence across all dates cannot be certified.

| Publication | First reread HTML SHA-256 | Follow-up claims SHA-256 |
| --- | --- | --- |
| US20250030016A1 | `d5d69422f154dd0092f6103674ca1fb2952215a4059136e91e1059400f0f2b19` | `200d60b409a63723ae57297c752c02bbafa4c0a8389fd92d3ccb7e08a534d627` |
| US20190020043A1 | `18b1f8769d9f74da2d0a5dfb38a79aaf4e5b14252694a684a25a6ca98341ee5c` | `4ae04b88ec9f9dd8abcd5d5a0bd40a45b2fcca48b8dca6327af4dd2ffa4024bb` |
| US20190020031A1 | `88d269f752eb07e748272df7b19f6f4f75c4650be8af92944e9c38fc6be04578` | `ad36be0aefce7d13f515f4086444d3e682161c9aca5bd1d210b1ecafe202f760` |
| JP2024061286A | `4c0eadd59009e9ab946424ef08a241185b9969a5cdf90ee6ae7408dad8693ec6` | `5f8ef1dce5112151942717aead36419b6d68e3cd6f79d90a1464be7611cb2e4f` |
| US10840504B2 | `593856450f82a2995eb1004f11762b12b7a623939cec9b4c1116eabecead002c` | `911c234e7f5a8d056dc1414d51fa9f09a3fda3f852319132c0f802f898c37fe4` |

I reproduced the missing claim sections for BS6 #4 (AU2003223193A1) and BS7 #3 (EP0830509A4) on two requests each. The displayed family IDs 27752791 and 23936380 match US6728129B2 and US5900405A respectively. The accessible US claims address data memory and an electrically responsive material. Missing national texts remain unknown. They do not appear decisive for this limited mechanism screen. BS4 #5 remains a title-only exclusion. A single dynamic search index, translation limits and the top-five cutoff prevent any inference of comprehensive coverage.

**Recommendation.** Keep the bounded prior-art narrowing and the access caveats. Screen a fixed-volume, fixed-duty comparison against the best direct redox and mediator-only alternatives. Include hold loss, auxiliary inputs, counter-reaction and reset. Reject a switched-path benefit if it disappears on matched net terminal work. Escalate unresolved attribution or missing work traces as unknown. Do not advance stages on this review alone.
