# Primary and independent screening reconciliation

The [repeat](repeat/hits.csv) ran the same six queries through the same web index with a separate reviewer. It tests repeatability of a bounded search. It is not an independent experiment or a second patent database. Use [the crosswalk](crosswalk.csv) to link the 21 retained repeat identities to the primary records. Preserve duplicates and exclusion reasons in the original logs.

| Query | Difference and adjudication |
| --- | --- |
| A1 | Three works recur. Primary-only S-0017 concerns structural isomers. Repeat-only X04 is a thermal contrast included below. Neither shows a rechargeable electrical service. |
| A2 | Both retain S-0020 through S-0022. Redacted signed links for the thesis resolve to the same DOI. The two S-0020 locations represent one article. |
| A3 | The same four studies remain after merging duplicate URLs. |
| B1 | Five matching publications. Apply the shared-priority correction in [B notes](B/notes.md) to avoid counting the first three as independent inventions. |
| B2 | The repeat excludes shunt and standby switching as unrelated. Preserve S-0042–0044 as system contrasts only. EP4434102A1 in the repeat is an additional publication of S-0045. X17 retains its distinct claim locator. |
| B3 | Five matching publications across four displayed families. Keep the application and grant versions of S-0049 distinct for claim comparison. |

The primary reviewer preserves more negative controls for B2. Neither classification licenses a conclusion about molecular switching from circuit switching. Of eleven scholarly identities retained in each A screen, ten overlap. All ten retained B repeat families map to the primary B records. These descriptive counts cannot estimate the probability of missing a relevant publication.

## Repeat-only comparison

[Shangguan et al., X04](repeat/sources.md), DOI 10.1039/D2SC01873J, Figs. 3d–g and 4c. An optical input changes molecular configuration and phase. The measured output relates to light and heat. Low-temperature thermal performance leaves open the work available at electrical terminals after charging and resetting. This supplemental contrast carries the local X04 identity throughout.

## Patent metadata control

The coordinator checked all 37 publication URLs in [B sources](B/sources.md) against their Google Patents HTML on 2026-12-12 UTC. Both passes matched publication, displayed priority date, publication date and family identifier to the corresponding source section. This verifies transcription of metadata, with no determination of legal effect.

- [First pass](patent-metadata.csv) used HTML elements matching `.claim[num]` or the class `.claim`. Thirteen pages returned no such elements. A blank digest here describes the selector failure.
- [Second pass](patent-sections.csv) used `section[itemprop=claims] [itemprop=content]` on a fresh retrieval. All 37 pages returned one section. Each SHA-256 covers the UTF-8 encoded text of the selected elements, joining BeautifulSoup html.parser stripped strings with one space within an element and newline between elements. Counts refer to DOM elements. They cannot establish the number of independent claims.
- The [lane's own hashes](B/notes.md) and these checks refer to different extraction boundaries. No new family entered the search. Spot checks against the patent publications confirmed the pulse example in S-0041, the capacity and efficiency examples in S-0048 and S-0055 and the external-load claim in S-0078.
