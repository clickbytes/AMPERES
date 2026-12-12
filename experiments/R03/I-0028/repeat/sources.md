# I-0028 · Repeat companion publication lookup

**Partial evidence only. Retry limit exceeded on two inaccessible links.**
The two UConn repository records exposed different link IDs with the same
labels. I opened the links from record 5 after trying record 1 and its
retry. They resolved to the same two URLs. Those additional failed calls
exceeded the [protocol](../PROTOCOL.md) by one attempt for each URL. They
returned no source material. Exclude those calls from evidence and do not
count this lane as a fully compliant replication.

The in-scope search and earlier landing extracts corroborate the paper and
cohort. They do not establish nominal ambient temperature, measured cell
temperature, or an available matched run. I identified no publicly readable
methods manuscript in the inspected results. No general absence claim.

## Coverage

UTC on 2026-12-12. I previously screened I-0012 and I-0027. I did not see
the current primary report. [hits.csv](hits.csv) contains the literal
queries, start times, five ranks each and all ranked URLs. Q1 and Q2 were
separate medium web.run searches at 11:40:53 and 11:40:54 with no recency
filter. All eight distinct ranked URLs opened at 11:41:02. Successful
opens were indexed extracts. Direct retries returned no successful bodies
to hash. No archives, sample rows, fitted results, communications, alternate
access to restricted material or extra searches.

## Reading evidence by rank

The target DOI is 10.1016/j.jpowsour.2024.235813. Publisher title, author
list, journal, article number and year agree with the lab and dataset
citations. The author repository title uses singular Resistance. No claim
of an identical manuscript version follows.

| Group and rank | Reading depth and locator | Finding |
|---|---|---|
| Y1 Q1.1, Q2.2 | Elsevier ScienceDirect PII S0378775324017658, indexed search extract, article header and Highlights. Page inaccessible, direct retry 403. | Nowacki et al., Journal of Power Sources, 1 February 2025, article 235813. Highlights distinguish a public NMC cohort and new LFP cohort. |
| Y2 Q1.2 | ScienceDirect PII S2949822826000614, indexed search extract on dataset availability only. Page inaccessible, direct retry 403. | Different citing paper links the target DOI. Its own DOI and edition unknown. No protocol transfer. |
| Y3 Q1.3, Q2.1 | UConn REIL Datasets 1, primary landing extract, Abstract/Description paragraphs 1–3, Terms of Use, Recommended Citation and file labels. Release version unknown. | Target DOI, CC BY 4.0, LFP/graphite. See programme below. |
| Y4 Q1.4 | REIL-UConn GitHub, README section Paper Details & Abstract, second and third abstract paragraphs, revision unknown. | Author-provided abstract describes 100 s current pulses and two datasets. Scripts and processed data are described. No manuscript methods read. |
| Y5 Q1.5 | Canyam search metadata identifies target DOI. Ranked URL returned a login page. | No article text or independently confirmed edition. No login attempted. |
| Y6 Q2.3 | UConn REIL Datasets 5, primary landing extract, Abstract/Description paragraphs 1–3, Terms of Use and Recommended Citation. Release version unknown. | Same target citation and cohort description as Y3. Treat as one empirical lineage. |
| Y7 Q2.4 | UConn lab Publications, 2025 paper entry 17. | Journal of Power Sources 628, 235813, 10 pages, 2025. Bibliography only. |
| Y8 Q2.5 | Lemonergy secondary extract, revision 2e213cf, opening paragraph, licence and citation, retrieval listed 2026-11-11. | Summaries for the same study. The 1.2 Ah catalogue label does not establish revision or thermal conditions. |

Y3 and Y6 identify 64 LithiumWerks APR18650M1B cells under 11 conditions
with 1 Hz cycling and reference-test sampling. Reference tests at roughly
3.5-day intervals include constant-current pulses at three states of charge.
The 80% remaining capacity endpoint concerns ageing. No step voltage
cutoff, verified 2.16 W profile, nominal 25 °C facility condition or cell
thermometry was identified in these primary extracts. No conditions are
transferred from the NMC cohort. Eligibility remains unknown.

## Access and deduplication

- At 11:41:17 I opened the [README](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=0&type=additional)
  and [CyclingParameters](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1000&context=reil_datasets&filename=2&type=additional)
  documentation links on Y3. Both web opens were inaccessible.
- At 11:41:26 the sole direct HTTPS retry batch for Y1, Y2 and those two
  Y3 URLs returned HTTP 403 for each. The four body limits were 2 MiB
  each. No original response bodies read.
- At 11:41:33, Y6 README and parameter links resolved to the same two
  destinations and failed again. These excluded attempts are the deviation
  above. In the same batch the Y8 [secondary manifest](https://lemonergy.com/data/ageing/uconn-reil-2025/manifest.json)
  returned an indexed extract, schema 1, batches / Group 1 reporting
  1.5C discharge at 60% depth. This secondary detail is outside the
  conclusion above. No further retrievals.

For future limited screens, deduplicate equivalent file labels on records
sharing title, authors and file sizes before resolving any opaque link.
