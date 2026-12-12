# Independent repeat · I-0001

## Scope and blinding

I ran A1–A3 and B1–B3 from [FROZEN.md](../FROZEN.md) without consulting the primary lanes. The protocol and initial scoping records were known. This repeat used the same search tool and dynamic index as specified, so it checks retrieval and interpretation within one service. It provides neither a separate database nor a human expert review. All retrievals occurred on 2026-12-12 UTC. The [screening register](hits.csv) uses the start time of each web.run call. Each call had one search string, medium response length and no recency filter. Rank follows URL order, with wrapped title lines joined. The first five URLs were available for each query. Counts refer to screened URLs, never database totals.

| Query | Exact string | Screened | First records | Duplicates | Exclusions |
| --- | --- | ---: | --- | ---: | ---: |
| A1 | electrochemically rechargeable molecular isomer energy storage electrical discharge | 5 | X01, X02, X03, X04 | 1 | 0 |
| A2 | redox mediated isomerization electrical work recovery | 5 | X05, X06, X07 | 1 | 1 |
| A3 | metastable battery redox switching | 5 | X08, X09, X10, X11 | 1 | 0 |
| B1 | site:patents.google.com electrochemical isomerization electrical energy storage battery discharge | 5 | X12, X13, X14, X15, X16 | 0 | 0 |
| B2 | site:patents.google.com molecular switch rechargeable battery redox energy storage | 5 | X17 | 2 | 2 |
| B3 | site:patents.google.com redox targeting flow battery mediator energy storage | 5 | X18, X19, X20, X21 | 1 | 0 |

## Interpretation

- Of 30 ranked URLs, 21 have a first record (9 inclusions and 12 contrasts), 6 are duplicate works or patent family members, and 3 are excluded. [Sources](sources.md) retain 11 scholarly works and 10 included Google Patents family IDs. Shared priority links join X12–X14 into one related group, leaving eight included patent groups if linked lineages are collapsed. This grouping is for evidence dependence only.
- X01 and X06 document externally powered switching. X05 gives the strongest broad positive evidence for an electrically discharged switch in redox chemistry. It involves a dimer and an electroactive mediator. It does not show that an E/Z configuration alone is the electricity-bearing reservoir. The prediction is supported for a broad bond-changing redox interpretation only. Under the strict same-composition isomer interpretation the prediction remains unsupported by this sample. X08 illustrates that a metastable intermediate may dissipate energy.
- X18–X21 establish precedence for mediated charge transfer, potential alignment and separator design. X16 describes electrical regeneration. Charging, regeneration, changing transport and useful electrical delivery must be accounted for separately. No matched complete-device advantage follows from these patent claims.
- The screened passage in A2 rank 3 concerns electrode-driven synthesis. B2 rank 1 (RU2768263C1, grant 2022-03-23, priority 2021-05-20, family 80819816, sole translated claim) switches a parallel power source. B2 rank 3 (US10700386B2, grant 2020-06-30, priority 2016-10-25, family 61970519, claim 1) uses a shunt. Those two concern circuit routing. Neither illustrates productive isomer recovery. Their source IDs stay blank.
- Narrow the question to the incremental contribution of configuration under matched electrical recharge, rest and discharge. Compare the best feasible direct path with the switched path, including any independently active mediator, counter-reaction, pumps and reset. Prespecify target duty, retained state, full enclosure, uncertainty and achievable parameter ranges. Reject the asserted benefit if replay on independent matched traces shows no additional net useful work after all inputs and displaced volume. If constituent contributions cannot be disentangled, record unknown.
- This repeat alone cannot adjudicate H6, certify priority or accept R00. The selected queries retrieve switches that manage transport or power routing as well as storage. E/Z-specific coverage is thin. Do not equate lack of a decisive match with novelty.

## Access and source integrity

All six frozen searches returned results on their first attempt. Search extracts may be visible even when the linked page cannot be opened. I retried failed web lookups once. The publisher opens for X03, X05 and X07 remained inaccessible. X03 used the PubMed extract via SX3 and X07 the indexed publisher abstract. X09 returned a PubMed placeholder and then a browser check. The additional PMC13480800 lookup still returned a browser check on retry. I used the publisher abstract via SX4. X10 returned a browser check initially but opened on retry. For X06 and SX8 rank 1, the search service returned a signed download URL. I retained the path and page where available, removed all query parameters on that URL, and located the durable DOI by SX7. No credentials or full articles are retained.

X05 was accessible through the SX2 PMC extract and Europe PMC's public XML endpoint. The [PMC HTML page](https://pmc.ncbi.nlm.nih.gov/articles/PMC13614088/) failed a direct web lookup and retry. The XML retrieval used the URL in X05 via PowerShell Invoke-RestMethod and a byte-level GET for the article hash and MathML. XML SHA-256 `74bf55420520b55c451477aec94de2a74bbc098945eb2f44923c99639ca2526f`. The eq. 3 image web lookup and retry failed, then the image at the XML-specified CDN location opened via a byte-level GET. MD5 `025752c8bcc4dba419202e731ee936a5` matches the XML media identifier. The article content and image are not redistributed. The source record separates an audit of the notation from reported experimental evidence.

All 15 patent hits were checked at claim level. I used Claims, Applications Claiming Priority and Publications on the linked Google Patents pages. Additional grant lookups for X14, X18 and X19 use the links in their records. These checks cover selected independent claims. They are not exhaustive claim charts.

## Supplemental lookups

These are follow-up leads and contrasts, outside the 30 frozen hits. For reproducibility the lists below retain the first five URLs surfaced by each additional query, or all if fewer. The notes identify which records informed interpretation. Listing a URL does not imply full review. The same web search settings were used as above.

### SX1 · 2026-12-12 09:46:22 UTC

`"electrical energy" "isomerization" molecular photoswitch direct electrochemical energy discharge electrical power battery`

The titles point to molecular motion and thermal storage. No direct electrical-discharge evidence was taken from them.

1. <https://pubs.acs.org/chreay/article/120/1/200/1643791/Photo-and-Redox-Driven-Artificial-Molecular-Motors>
2. <https://pubs.acs.org/doi/abs/10.1021/acs.chemrev.9b00291>
3. <https://pmc.ncbi.nlm.nih.gov/articles/PMC5795756/>
4. <https://pmc.ncbi.nlm.nih.gov/articles/PMC12759196/>
5. <https://centri.unibo.it/clan/en/publications/2020-286-chemrev-photo-and-redox-molecular-motors-lr.pdf/%40%40download/file/2020-286%29%2520ChemRev-Photo%2520and%2520redox%2520molecular%2520motors%2520LR.pdf#page=8>

### SX2 · 2026-12-12 09:47:11 UTC

`"Redox-Mediated Reversible C–C Bond Cleavage" flow cell discharge efficiency electrochemical mediator discharge voltage`

Rank 1 resolved the flow-cell results and mechanism in X05. The other links point to the same DOI.

1. <https://pmc.ncbi.nlm.nih.gov/articles/PMC13614088/>
2. <https://pubs.acs.org/apcach/article/doi/10.1021/acsphyschemau.6c00053/5256014/Redox-Mediated-Reversible-C-C-Bond-Cleavage-in?searchresult=1>
3. <https://pubs.acs.org/apcach/article/doi/10.1021/acsphyschemau.6c00053/5256014/Redox-Mediated-Reversible-C-C-Bond-Cleavage-in>
4. <https://pubmed.ncbi.nlm.nih.gov/42799172/>
5. <https://pubs.acs.org/apcach/article-abstract/doi/10.1021/acsphyschemau.6c00053/5256014>

### SX3 · 2026-12-12 09:47:13 UTC

`"Electron Storage System Based on a Two-Way Inversion" redox storage radical potential`

Ranks 3 and 4 identify the two-way hysteresis finding in X03. The tertiary index was used only as corroborating metadata.

1. <https://pubs.acs.org/doi/full/10.1021/jacs.9b12762>
2. <https://pubs.acs.org/jacsat/article/142/11/5162/1445141/Electron-Storage-System-Based-on-a-Two-Way>
3. <https://pubmed.ncbi.nlm.nih.gov/32101420/>
4. <https://starfos.tacr.cz/en/vysledky-vyzkumu/RIV%2F61388955%3A_____%2F20%3A00523365>
5. <https://starfos.tacr.cz/vysledky-vyzkumu/RIV%2F61388955%3A_____%2F20%3A00523365>

### SX4 · 2026-12-12 09:48:04 UTC

`"Kinetic Regulation" "Metastable Over-Lithiated" voltage hysteresis shells surface oxygen redox`

Rank 3 provided the publisher abstract for X09. No independent replication is counted.

1. <https://onlinelibrary.wiley.com/doi/10.1002/ange.1866214>
2. <https://pubmed.ncbi.nlm.nih.gov/42345520/>
3. <https://onlinelibrary.wiley.com/doi/10.1002/anie.1866214>
4. <https://visualize.jove.com/42345520-kinetic-regulation-of-anionic-redox-reaction-voltage-by-metastable-over-lithiated-surface-shells-formation-for-high-energy-density-batteries>
5. <https://www.citedrive.com/en/discovery/kinetic-regulation-of-anionic-redox-reaction-voltage-by-metastable-overlithiated-surface-shells-formation-for-highenergydensity-batteries/>

### SX5 · 2026-12-12 09:48:06 UTC

`"electrical energy" "molecular solar thermal" direct conversion electrochemical discharge photoswitch electricity isomer`

Rank 1 repeats X02. Ranks 2, 4 and 5 concern triplet-sensitized photocharging. Their extracts concern light capture and thermal return.

1. <https://research.chalmers.se/publication/531041/file/531041_Fulltext.pdf#page=12>
2. <https://onlinelibrary.wiley.com/doi/10.1002/anie.202414733>
3. <https://pmc.ncbi.nlm.nih.gov/articles/PMC12759196/>
4. <https://pmc.ncbi.nlm.nih.gov/articles/PMC11720394/>
5. <https://pmc.ncbi.nlm.nih.gov/articles/PMC11720394/pdf/#page=1>

### SX6 · 2026-12-12 09:48:07 UTC

`site:patents.google.com electrochemical isomerization molecular solar thermal electrical discharge back-conversion photoswitch`

I checked each linked claim. Ranks 1 and 3 share family 42539500, priority 2009-02-12. Grant US9758881B2 (2017-09-12), claim 1, splits the solar spectrum for electrolysis, while published US20100200418A1 (2010-08-12), claim 1, permits external heating. Rank 2, US4004572A (grant 1977-01-25, priority 1975-06-30, family 24368978), claim 1, couples solar isomerization to heat recovery. Rank 4, US8950392B2 (grant 2015-02-10, priority 2008-07-14, family 41550980), claim 1, includes a light uptake station and catalytic heat release. Claim 3 adds thermal-to-electrical conversion. That is an indirect route. Rank 5, US20150167179A1 (application 2015-06-18, priority 2010-10-04, family 44907674), claim 23, concerns solar production of gas. These contrasts cannot establish direct electrical recharge and release from an isomer pair.

1. <https://patents.google.com/patent/US9758881B2/en>
2. <https://patents.google.com/patent/US4004572>
3. <https://patents.google.com/patent/US20100200418A1/en>
4. <https://patents.google.com/patent/US8950392B2/en>
5. <https://patents.google.com/patent/US20150167179A1/en>

### SX7 · 2026-12-12 09:48:50 UTC

`"Atomic Resolution Imaging of Molecular Photoswitches" Gerkman site:brandeis.edu`

Rank 1 identified the dissertation, date and persistent DOI for X06. The other publication lists were not used as evidence.

1. <https://scholarworks.brandeis.edu/esploro/outputs/doctoral/Atomic-Resolution-Imaging-of-Molecular-Photoswitches/9924022310101921>
2. <https://www.brandeis.edu/mrsec/research/publications.html>
3. <https://www.brandeis.edu/science/undergraduate-research/publications.html>
4. <https://www.brandeis.edu/biology/undergraduate/ugrad-publications.html>

### SX8 · 2026-12-12 09:48:52 UTC

`"redox-induced" photoswitch "21.5" Gerkman isomerization energy`

Rank 1 repeated X06. Other titles are unrelated to the sought thesis locator.

1. <https://s3.amazonaws.com/na-st01.ext.exlibrisgroup.com/01BRAND_INST/storage/alma/E9/6C/6F/BD/46/CC/13/64/EE/07/1B/81/05/AA/3C/8B/MikeGerkmansPhDthesis-Final.pdf#page=74>
2. <https://pmc.ncbi.nlm.nih.gov/articles/PMC9875246/>
3. <https://pubs.acs.org/doi/abs/10.1021/jacsau.2c00552>
4. <https://pubs.acs.org/jaaucr/article/3/1/131/1252937/All-Visible-Light-Photoswitch-Based-on-the>
5. <https://pdfs.semanticscholar.org/740d/add24c1134da403083550cd394be0b65f1ac.pdf#page=11>

### SX9 · 2026-12-12 09:49:15 UTC

`azobenzene conformational isomerization rechargeable batteries isomers electrochemical energy discharge capacity light dark`

Rank 1 raises a photo-assisted zinc battery precedent, checked further in SX11. Rank 3 distinguishes electrochemical azobenzene storage from thermally releasing photoswitches. The other titles concern thermal applications.

1. <https://www.sciencedirect.com/science/article/pii/S2352152X26041083>
2. <https://www.nature.com/articles/s41598-017-17906-w>
3. <https://pmc.ncbi.nlm.nih.gov/articles/PMC12038846/>
4. <https://link.springer.com/content/pdf/10.1007/s40820-022-00876-8.pdf#page=23>
5. <https://nmlett.org/index.php/nml/article/download/1130/1861/3496#page=23>

### SX10 · 2026-12-12 09:49:16 UTC

`site:patents.google.com azobenzene rechargeable battery isomerization discharge electrodes cathode`

The first claims were checked in each record. Rank 1, CN119481051B (grant 2025-09-26, priority 2024-11-05, family 94576620), concerns diazene negative electrode material. Rank 2, US12633563B1 (grant 2026-05-19, priority 2025-05-21, family 99821991), pairs organic diazene anolyte with an iron coordination catholyte. A specified E form in dependent claim 2 does not by itself establish an E/Z storage cycle. Ranks 3 and 4, CN116396323B (grant 2024-05-14) and CN116396323A (application 2023-07-07), share priority 2023-04-13 and family 87017701. Both concern azobenzene electrolytes. Rank 5, CN115995601B (grant 2026-02-17, priority 2021-10-18, family 85992691), concerns a polymer electrolyte containing azobenzene. These are related chemical functions, without the demanded complete-cycle evidence in claim 1. Chinese claim texts were read in translation. Formula images were not used to assess scope.

1. <https://patents.google.com/patent/CN119481051B/en>
2. <https://patents.google.com/patent/US12633563B1/en>
3. <https://patents.google.com/patent/CN116396323B/en>
4. <https://patents.google.com/patent/CN116396323A/en>
5. <https://patents.google.com/patent/CN115995601B/en>

### SX11 · 2026-12-12 09:49:39 UTC

`"Photo-induced isomerization in azobenzene-based organic molecules" Journal of Energy Storage DOI 2026`

Rank 1 lists Du et al., DOI 10.1016/j.est.2026.124444, issue dated 2026-12-15. The indexed excerpt describes external illumination influencing transport. The publisher open and retry failed, as did [Crossref metadata](https://api.crossref.org/works/10.1016/j.est.2026.124444) via web open and retry. A direct Crossref API read gave print month 2026-12, no published-online date and record creation on 2026-09-08. Creation does not prove publication. Excluded from pre-cutoff evidence pending verification of an eligible publication date. Other links do not resolve this issue.

1. <https://www.sciencedirect.com/science/article/pii/S2352152X26041083>
2. <https://open.eurekamag.com/research/110/716/110716183.php>
3. <https://ue.edu.pk/empprofile.php?id=1964&pg=jpaper>
4. <https://exaly.com/article-pdf/162292483/citation-report.pdf#page=6>
5. <https://openalex.org/awards/G7107095590>
