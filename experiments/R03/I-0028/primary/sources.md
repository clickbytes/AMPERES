# I-0028 · Primary open-version screen

The [frozen protocol](../PROTOCOL.md) yielded the [first five ranks per query](hits.csv). Each literal web.run search used medium length, no date filter and no further queries. The log gives query starts on 2026-12-12 UTC. Both ranked open batches began within the 11:40:58–11:41:01 UTC window. The duplicate Q2.1 reused Q1.3. All three ScienceDirect URLs returned access errors again on the sole web retry at 11:41:23. No downloaded bodies, file hashes or raw sample access. Web-index extracts are not file bytes. No repository clones, logins or contact.

## S-0212 — Publisher article

Q1.1 abstract page and Q2.2 article page, Elsevier, Journal of Power Sources 628 (1 February 2025), 235813, DOI 10.1016/j.jpowsour.2024.235813. Publisher search extracts only. The title, byline and Highlights identify Nowacki et al., short current pulses, three states of charge and distinct NMC and LFP datasets. No methods section or accepted manuscript obtained. No temperature, matched power, terminal cutoff or lot inference.

## S-0213 — Secondary citation

Q1.2, ScienceDirect PII S2949822826000614. Data availability paragraph in the search extract identifies the 64-cell, 11-condition M1B dataset and cites the target paper DOI. Edition and own DOI unverified. This citation does not supply independent cohort measurements.

## S-0214 and S-0217 — UConn REIL catalogue

Q1.3/Q2.1 record 1 and Q2.3 record 5. Original listing extracts, Abstract/Description paragraphs 1–3, Terms of Use, Recommended Citation and attachment labels. Both identify 64 LithiumWerks APR18650M1B cells under 11 conditions with 1 Hz records over 38 weeks. Periodic diagnostics include 100 s constant-current pulses at three states of charge. The 80% capacity criterion describes ageing termination, not a per-discharge cutoff. The listings cite S-0212 and specify CC BY 4.0 for the dataset. Treat as one lineage. No version distinction or attachment byte equality established.

## S-0215 — REIL-UConn repository

Q1.4, GitHub README extract, revision unknown. Opening paragraph and Paper Details identify the target DOI and authors despite singular “Resistance” in the README. The processed_data section, first four paragraphs, points to UConn record 1 for the 64 LFP cells, distinguishes the separate Aachen 48-cell NMC study and identifies processed CC and pulse features. This supports the paper-to-release link. No test ambient or complete service trace verified. The linked UConn listing was already inspected.

## S-0216 — Canyam

Q1.5 search snippet lists the target DOI, authors and 2025-02-01 date. Opening returned a login page. No version or article text verified.

## S-0218 — UConn laboratory bibliography

Q2.4, institutional page, 2025 item 17. Author list, title, volume 628 and article 235813 agree. No manuscript link observed on that entry. Revision unknown.

## S-0219 — Lemonergy catalogue

Q2.5, secondary introduction and attribution, battery-data revision 2e213cf. The summary distinguishes partial cycling from reference tests. [Linked manifest](https://lemonergy.com/data/ageing/uconn-reil-2025/manifest.json) opened 11:41:23, schema 1 extract, citation, article_doi, landing, licence, retrieval and cells fields. It names UConn record 1, the target article DOI and the same model. Reported hashes are not direct checks. Neither the catalogue nor the manifest establishes thermal conditions.

## S-0220 and S-0221 — UConn documentation attempts

The first two relevant documentation links on record 5, [README.txt](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=0&type=additional) and [CyclingParameters.csv](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=2&type=additional), opened 11:41:13 and failed. Both resolve to the locators previously attempted in I-0012. Single direct retries at 11:41:23 returned HTTP 403. Neither was read.

## Judgment

Bibliography and cohort linkage corroborated. No accessible open manuscript verified within the ranked screen. No primary sample rows sought or inspected. Raw-data absence cannot be inferred. No authoritative nominal ambient, cell temperature, per-run cutoff, matched fixed-power programme or revision mapping recovered. The release description leaves uncertainty, actual clocks, preparation and health unresolved for any specific run. Keep A, B and calibration ineligible on this evidence. R03 remains blocked.
