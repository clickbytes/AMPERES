# Lane B · patent review log

The [frozen protocol](../FROZEN.md) precedes retrieval. Search times below mark dispatch in UTC. All dates in this log are 2026-12-12. Searches used web.run search_query, one exact query per call, medium response, no recency filter. The site restriction targets Google Patents through a ranked web index. Its version, full database totals and coverage are unknown.

## Primary screen

The [hit register](hits.csv) preserves the first five URLs per query in response order. The query keys resolve to these literal inputs.

| Key | UTC | Exact string | Screened |
| --- | --- | --- | ---: |
| B1 | 09:45:11 | `site:patents.google.com electrochemical isomerization electrical energy storage battery discharge` | 5 |
| B2 | 09:45:16 | `site:patents.google.com molecular switch rechargeable battery redox energy storage` | 5 |
| B3 | 09:45:17 | `site:patents.google.com redox targeting flow battery mediator energy storage` | 5 |

All three calls returned results. No primary failures or retries. All 15 publications had accessible claim text. Thirteen Google Patents Family IDs remain after collapsing one cross-country pair and one application/grant pair. This count does not measure independent inventions. The primary set spans S-0037 through S-0049. Battery-level shunts and standby charging remain contrasts because they affect energy accounting. They do not qualify as molecular switching.

## Family reconciliation

The [source records](sources.md) use the publication's Google Patents Family ID as the first deduplication key. Priority and family links below refer to the sections headed Family, Applications Claiming Priority and Also Published As on those publication pages. Overlapping priority chains may join different displayed IDs. No definitive legal family construction was attempted.

- S-0037 through S-0039 share US201361763925P. S-0038 and S-0039 also share US201261715821P. S-0039 lists both US13/801,333 and US14/536,563 in its priority links. Count these as one linked cluster for conservative evidence accounting while retaining three different sets of claims.
- S-0042 and S-0043 share US201762452636P. The EP record also links US15/793,675 and the US record includes an earlier provisional US201662412327P. The headline priority dates differ. Preserve both records as one related cluster without treating the claims as identical.
- S-0045 joins CA and US publications via EP21208274.7 and PCT/EP2022/082004. The Canadian claim 1 and US claim 16 have different scope. S-0049 joins two versions of JP2022169140A. Claim 1 of the grant adds an electrolyte limitation. Never count either pair twice.
- S-0046 and S-0047 share a title, applicant and date but list JP2017-137318 and JP2017-137308 respectively. Retain two families. Their similar designs are weak evidence of independent replication. S-0048 and S-0049 have separate priority applications, dates and claimed controls.
- Collapsing the two overlapping primary clusters reduces 13 displayed IDs to 10 review groups. This sensitivity check does not change the documentary family count.
- Supplement S-0056 links two versions of US16/060,944 via US201562265587P. S-0090 displays 2005-02-23 as priority, which matches the filing date of the linked US11/064,363. That application's own priority column references 2004-04-06. Do not assign the earlier date to the screened claims on this evidence.

## What the evidence can decide

The primary search supports overlap for spatially mediated charge transfer, redox potential matching and regeneration pulses. In S-0048, Table 1, the reported charge efficiency rises while discharged charge falls between the cited endpoints. S-0041 [0114] reports recovery of charge capacity after an electrical pulse. Neither metric licenses a claim about net terminal Wh. No normalized performance comparison was attempted. A coulomb is a unit of charge, and energy requires the corresponding signed voltage history at the same port.

The additional searches test whether the isomerization terms lost specificity in the primary ranking. S-0055 reports electrical cycling of a diazene cell. S-0056 concerns photoswitching with thermal release. S-0078 explicitly recycles anolyte through a solar regeneration stage and supplies a load. Treating the three descriptions as one device would invent a missing coupling. In these extracts I could not verify an electrically recharged store whose retained configuration alone yields incremental electrical work after complete reset, with matched direct-path controls. This is a bounded non-confirmation, not a novelty finding.

The strongest remaining test is a paired direct versus switched pathway using the same redox couple and metered reservoir restoration. Require the same external volume, delivered duty and hold interval, and include electronics and pumping. A gain that disappears after auxiliary input and reset would falsify that proposed advantage for the pair. Even a positive comparison would still require lifetime and safety evidence.

## Supplemental queries

Each block gives the dispatch time, input and ranked URLs. The same first-five screen was used. BS6 returned only four URL results. These 34 appearances are separate from the primary denominator. Of these, 24 appearances map to 21 additional Family IDs. The other ten are excluded, including duplicate records of excluded families. A repeated URL is not additional evidence.

### BS1 · 09:46:14 UTC

`site:patents.google.com "isomerization" "electrical energy" electrochemical norbornadiene quadricyclane direct conversion electricity`

1. [Photovoltaic device](https://patents.google.com/patent/US20090065053A1/en) — Include S-0050.
2. [Systems and methods for solar energy storage, transportation, and conversion utilizing photochemically active organometallic isomeric compounds and solid-state catalysts](https://patents.google.com/patent/US8950392B2/en) — Include S-0051.
3. [Method to store solar energy in dispersion system of valency isomer](https://patents.google.com/patent/JPS60185065A/en) — Include S-0052.
4. [Heat accumulating device operated by photo-energy preserving compound](https://patents.google.com/patent/JPS613952A/en) — Include S-0053.
5. [A system for chemical conversion and electrical energy generation](https://patents.google.com/patent/WO2018236720A1/en) — Include S-0054.

### BS2 · 09:46:16 UTC

`site:patents.google.com photoisomerization "battery" "electrical energy" azobenzene "electrochemical" molecular solar thermal switch extraction`

1. [Redox flow battery](https://patents.google.com/patent/US12633563B1/en) — Include S-0055.
2. [Polymer based solid-state solar thermal fuels](https://patents.google.com/patent/US10865336/en) — Include S-0056.
3. [Dispositif photo-électrochimique comprenant un matériau de stockage d'électrons, utilisation d'un matériau de stockage d'électrons ou d'un dispositif le comprenant, procédé de production photocatalytique d'un produit, batterie autophotorechargeable, procédé de détection d'oxygène, procédé de détection de lumière et procédé de détection d'un analyte](https://patents.google.com/patent/WO2026027678A1/fr) — Include S-0077.
4. [Conversion of solar energy to chemical and electrical energy](https://patents.google.com/patent/US4215182A/en) — Include S-0078.
5. [Battery pole piece, preparation method thereof, secondary battery and electric equipment](https://patents.google.com/patent/CN119208503A/en) — Include S-0087.

### BS3 · 09:46:57 UTC

`site:patents.google.com/patent "isomerization" "redox" "energy storage" "azobenzene" isomer electrode photo-rechargeable battery electrical discharge`

1. [Thermal storage materials and applications thereof](https://patents.google.com/patent/US20220220871A1/en) — Include S-0079.
2. [Sunlight-activated phase change materials for controlled heat storage and triggered release](https://patents.google.com/patent/WO2022169879A1/en) — Include S-0080.
3. [Arylazo-heteroaryl compounds and their use for long-term thermal energy storage](https://patents.google.com/patent/US20230053197) — Include S-0081.
4. [Sunlight-energy-storing method](https://patents.google.com/patent/US4449516A/en) — Include S-0082.
5. [A photoswitch based on azo molecule isomerization](https://patents.google.com/patent/CN117142980A/en) — Exclude. Optical switching in claim 1, no identified storage service.

### BS4 · 09:46:59 UTC

`site:patents.google.com "molecular solar thermal" "electrochemical" electricity generation solar isomerization molecular energy battery azobenzene`

1. [Polymer based solid-state solar thermal fuels](https://patents.google.com/patent/US10865336/en) — Repeated family or URL S-0056.
2. [Molecular solar energy storage](https://patents.google.com/patent/WO2019106029A1/en) — Include S-0083.
3. [Arylazo-heteroaryl compounds and their use for long-term thermal energy storage](https://patents.google.com/patent/US20230053197) — Repeated family or URL S-0081.
4. [Method and system using small molecule absorbers to create a photothermal actuator](https://patents.google.com/patent/US12398702B2/en) — Include S-0088.
5. [Nucleic acid amplification using molecular photo-switches](https://patents.google.com/patent/WO2026107334A1/en) — Exclude. Unrelated application screened by title only.

### BS5 · 09:47:06 UTC

`site:patents.google.com/patent battery "isomerization" "redox-active" "electrochemical energy storage" isomerization battery discharge cis trans molecular rechargeable electrodes`

1. [High performance inorganic complexes for next-generation redox flow batteries](https://patents.google.com/patent/US10840504B2/en) — Include S-0084.
2. [Iron based flow batteries](https://patents.google.com/patent/WO2012167057A2/en) — Include S-0085.
3. [Bio-inspired polyflavin electrodes for energy storage devices](https://patents.google.com/patent/CA2956751A1/en) — Include S-0086.
4. [Advanced ion exchange membranes and applications thereof](https://patents.google.com/patent/WO2025128460A1/en) — Exclude. Membrane component in claim 1, no storage cycle or matched comparison identified.
5. [Carbonaceous structure including hollow carbon nanocage, and energy storage device using the same](https://patents.google.com/patent/KR20220132900A/en) — Include S-0089.

### BS6 · 09:47:07 UTC

`site:patents.google.com/patent "electrochemical energy storage" "molecular switch" "energy storage" "redox" isomerization molecular battery rechargeable conformational change`

1. [Multistate triple-decker dyads in three distinct architectures for information storage applications](https://patents.google.com/patent/US6728129B2/en) — Exclude. Claim 1 stores data in oxidation states.
2. [Nano memory, light, energy, antenna and strand-based systems and methods](https://patents.google.com/patent/US7671398B2/en) — Include S-0090.
3. [Multi-color electrochromic devices](https://patents.google.com/patent/US20220214591A1/en) — Exclude. Electrochromic device preparation in claim 1.
4. [Multistate triple-decker dyads in three distinct architectures for information storage applications](https://patents.google.com/patent/AU2003223193A1/en) — Exclude. Family 27752791 linked to US6728129B2 via US10/079,938. Claims unavailable.

### BS7 · 09:47:23 UTC

`site:patents.google.com/patent battery "conformational change" "electrical energy" reversible storing electricity molecular energy storage electrochemical molecular switch charging discharging polymers`

1. [Polymers responsive to electrical energy](https://patents.google.com/patent/US5900405A/en) — Exclude. Electrical stimulus changes polymer behavior in claim 1. No storage service identified.
2. [Molecular actuators, and methods of use thereof](https://patents.google.com/patent/US7658868B2/en) — Exclude. Polymer claim 1 and actuator abstract. No storage service identified.
3. [POLYMERS SENSITIVE TO ELECTRICAL ENERGY](https://patents.google.com/patent/EP0830509A4/en) — Exclude. Family 23936380 linked to US5900405A through US08/487,594. Claims unavailable.
4. [Molecular actuators, and methods of use thereof](https://patents.google.com/patent/US20070215839A1/en) — Exclude. Actuator family 29711901 shared with US7658868B2 via US36588902P. See claim 1 and abstract.
5. [Polymer based solid -state solar thermal fuels](https://patents.google.com/patent/US20180355234A1/en) — Repeated family or URL S-0056.

## Access and reproducibility

Published texts were retrieved from the Google Patents HTML /en pages using Python urllib.request and BeautifulSoup. Claim numbers, descriptions, priority links and results were examined selectively. Reproduction starts with the exact query keys above, then reads the URL for each publication in [sources.md](sources.md). For JP, RU, KR and CN texts, English machine translations may distort scope. For WO2026027678A1 the search URL points to /fr and the review used /en. For shortened publication numbers US10865336 and US20230053197, the page titles supply the kind codes. The 2026 grant dates reflect the index on the stated date. Neither current legal status nor completeness of any national register was verified.

BS6 rank 4 and BS7 rank 3 had empty claim sections after one retry each. The same-family US claims identify data storage and responsive materials respectively. Both inaccessible versions remain flagged. No supplemental query failed. Separate web.run find checks used strings `0.786` on [S-0048](https://patents.google.com/patent/US20240363880A1/en), `98 C` on [S-0041](https://patents.google.com/patent/US20240136561A1/en) and `71.2%` on [S-0055](https://patents.google.com/patent/US12633563B1/en). These cross-check extraction from the same publications and do not add independent observations.

### Response identifiers

SHA-256 digests of the HTML responses used for the included extracts, with UTC completion times. These identify changing web responses and are not hashes of the original patent office documents. The alternate forms above identify the requested paths for shortened numbers. No full text is redistributed.

| Record | Publication | UTC | HTML SHA-256 |
| --- | --- | --- | --- |
| S-0037 | US9728814B2 | 09:45:52 | `5ccd7a9e3e8895b7dd9318f4ec5678ac5384275a1c5e717956d5e9c75fe2e5a8` |
| S-0038 | US9312522B2 | 09:45:52 | `3f11bb5f4a4956341cc29256b830694d6598b4d24dac0c8d5e654cdf0a257e00` |
| S-0039 | US20200076006A1 | 09:45:52 | `06f1463971ac3d71e134f964a73cbaf6d25ad90ae29dcabdbefbd290666756b8` |
| S-0040 | US5436087A | 09:45:53 | `618618c4aeb53cd9ff9b50369a4de4e39e401d45c9adab44d390d38bce283e4f` |
| S-0041 | US20240136561A1 | 09:45:53 | `bacc820b34607d2d6148074d1c88761d3a2e41ee8b1e1a54f25d2a8ad6809886` |
| S-0042 | EP3577707A1 | 09:45:53 | `4b8af7e0f1d538e628b29c1f16639097c0a48ce47acf327f7720399039f2eaa7` |
| S-0043 | US10700386B2 | 09:45:54 | `19e77dcb6312f2a83c6b5660c74d4688404c3de4f59c0a05bc8c1de03cce5f9a` |
| S-0044 | RU2768263C1 | 09:45:54 | `e67cb03595c495fae84a100fa17c88b3ed1f9c1170e4a7dcc2e155ddb63236d5` |
| S-0045 | US20250030016A1 | 09:45:54 | `6aa3ac92efe2c492f4d282abca54f20ed99a4427b45bcbf58cda6f9b487953c1` |
| S-0045 | CA3238659A1 | 09:45:55 | `895cbda3faf4d845d8d7058d9f1414f2e01a31d9b106f8411cac0f962a18e87b` |
| S-0046 | US20190020043A1 | 09:45:55 | `67265585e41d6f916d1134a64d45f6473f4dcb095040713d2f4fa8e871dc224e` |
| S-0047 | US20190020031A1 | 09:45:55 | `620ad4da79aff4eed613207b5edd83a54edcb4f88cd381143deb13fbd6ff31e7` |
| S-0048 | US20240363880A1 | 09:45:56 | `e3f289e963a23f0bb125d636e4525db6487e6a278f32d66d231d5c144f7741a1` |
| S-0049 | JP2024061286A | 09:45:56 | `c85a59711d9250ef5fa898af7d063b4bdb0af7db916370e22c2c7e2b30a368eb` |
| S-0049 | JP7915953B2 | 09:45:56 | `724c69dc32699bfb8851a360f47f03fb21fb9e4e564e877dce55c74e7c646e66` |
| S-0050 | US20090065053A1 | 09:46:26 | `fae263cb3e786140313b8cf955a52fc72f4c94381310f47795c17b159e8aaa9f` |
| S-0051 | US8950392B2 | 09:46:26 | `9b4dcae368127750e0c8929ee83e90579bf632f34cc0e779679a9e7b9fece9cf` |
| S-0052 | JPS60185065A | 09:46:26 | `db81deb2bf6ba4f097e7593d724ce7089a987fdeb8df06fcb0fea194b8de21bc` |
| S-0053 | JPS613952A | 09:46:26 | `b71a965a46a35ac9feae7e742838564ddf5e159084b883ba141c240b206e9c4d` |
| S-0054 | WO2018236720A1 | 09:46:27 | `4b1faa5d054c9beafcb3eaa545d46c10978c1f8f9370617367f2d594c03bbb34` |
| S-0055 | US12633563B1 | 09:46:27 | `bed4c51a8c470e5cc10c233162440dec9fdc6a0c63dd27d90f6ab71b1e93decb` |
| S-0056 | US10865336B2 | 09:46:28 | `2acda65af441442a9160d70b9497dad648a2d8815a13e4bedd886290150a442d` |
| S-0056 | US20180355234A1 | 09:47:35 | `e455b3d7e8d2133bf84fb4985bfd677526658f76a1627bed8b3b1724f53ba6da` |
| S-0077 | WO2026027678A1 | 09:46:28 | `62401bf44a904e16f6d5c45f8146a6498482c407c2f7093044f95e669ef802d4` |
| S-0078 | US4215182A | 09:46:29 | `0f5cdd9acd41176f7994630ec15123c2d670cfb80a6913d7e425ec30cdb39024` |
| S-0079 | US20220220871A1 | 09:47:32 | `290ab4208940af5699075f0b862c76b98fd408545bc461ff5145e1ae1f95a88a` |
| S-0080 | WO2022169879A1 | 09:47:32 | `45a152b0f294f46dad286f06b50079473a19bf1fd6aa24d9dd3b997d95f20529` |
| S-0081 | US20230053197A1 | 09:47:32 | `22986b27653c46d3f875168eef59147897d64a7fb6be792b1a1364233a237d9c` |
| S-0082 | US4449516A | 09:47:33 | `7236285168d16d49dde74193f50d830d753e3da532f2194d88721c81a29b7023` |
| S-0083 | WO2019106029A1 | 09:47:33 | `833abda79979b805e79d909ad11225a1b404dad9ec350e6e36009d322a28ff22` |
| S-0084 | US10840504B2 | 09:47:35 | `8f284c8d42038c47520e462eb51fdc65663ea42a7197923ab84d2b20c560ca50` |
| S-0085 | WO2012167057A2 | 09:47:34 | `eabc3f6a7a6e2bf44cb05163e3ae6b0b286b33738d241ba69f136af5056dcf5a` |
| S-0086 | CA2956751A1 | 09:47:34 | `69b676ba212abeca00962973b74a8382a0b8aa90bdb280c7d56daba36c829bf2` |
| S-0087 | CN119208503A | 09:46:29 | `0bae9cd26b9aeea4e4000dad63f7a782a23f64d8717b51daf50a52ea219dcfea` |
| S-0088 | US12398702B2 | 09:51:22 | `a8fc7b510bb3a807075af001efe1621bdb068bacdc827d527e1c719feb825198` |
| S-0089 | KR20220132900A | 09:51:22 | `b366c85b41b8105711f5850815056e084c01074798e8bc95e09a4dba2ee1abc6` |
| S-0090 | US7671398B2 | 09:51:23 | `d30532772f31b5d5a5b04c451c2e41918a60ba4e7a772a8d7bb616c596ac3d25` |
