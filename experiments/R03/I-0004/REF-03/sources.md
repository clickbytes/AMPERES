# REF-03 · A123 APR18650M1-A

**Blocked by missing evidence (H2).** The exact designation occurs in
S-0128. None of the ten screened records establishes a reusable matched
measurement. Delivered Wh remains null. This does not exclude other
datasets or establish that the cell cannot meet the service.

## Search and access

On 2026-12-12 UTC I ran the two [frozen](../PROTOCOL.md) literal web.run
queries separately at medium length, without a recency filter. [hits.csv](hits.csv)
records their start times, the first five results of each in order and the
URL for every source below. Q1 and Q2 follow protocol order. The search
index version is unavailable. All ten opens returned extracts. No source
files were obtained as original bytes, so SHA-256 is unavailable. No data
were redistributed or integrated.

For S-0128 the PDF text and figure description were accessible. The PDF
screenshot request at zero-based index 89 failed twice as inaccessible.
Direct HTTPS retrieval of the same URL without the page fragment failed
twice on self-signed certificate verification. I retained verification
and used only the indexed extract. The page number for Figure 33 below
is the printed number. The drawing could not be visually confirmed.

## Source register

All PDF entries are extracts. Reuse permission for computation is unknown
unless a listing indicates a licence. Copyright notices alone give no
affirmative permission in this screen.

| ID | Hit | Publisher, version and inspected location | Judgment |
|---|---|---|---|
| S-0121 | Q1.1 | A123 Systems, 2008, TI community mirror, p. 1 model heading, ratings and copyright | Unknown suffix. Title says March and filename April. Body names APR18650M1. |
| S-0122 | Q1.2 | Lithium Werks, June 2021, Master Instruments mirror, p. 2 discharge profiles and footer | Incompatible M1B in the plot despite M1A filename. C-rate curves at 23 °C. |
| S-0123 | Q1.3, Q1.4 | A123 Systems, 2007, PMAC and Master Instruments mirrors, p. 1 heading, ratings and copyright | Unknown suffix. Probable same sheet based on text and year. Grouped conservatively without byte identity. Q1.4 has conflicting ANR26650M1 title, M1A filename and APR18650M1 heading. |
| S-0124 | Q1.5 | Lithium Werks, January 2019, a123batteries mirror, p. 2 dimensions, discharge profiles and footer | Incompatible M1B, C-rate curves at 23 °C. Distinct edition from S-0122. |
| S-0125 | Q2.1 | A123 Systems, February 2013, 493005-001E, UiS appendix G compilation, embedded guide cover and Appendix A Table 5, PDF p. 129 | Unknown equivalence. APR18650M1A in table and ANR18650M1A in lead-in. Listed cutoff 1.6 V differs from S-0128. No merging. |
| S-0126 | Q2.2 | Lemonergy secondary extract, UConn/ISU/ILCC, Nowacki et al. 2025, introductory paragraph and dataset metadata, retrieval listed 2026-11-11 | Incompatible Lithium Werks M1B cohort. CC BY 4.0 listed for these data. |
| S-0127 | Q2.3 | Lithium Werks, August 2018, Akku500 mirror, cell data heading and p. 2 footer | Incompatible M1B, another sheet edition. |
| S-0128 | Q2.4 | A123 Energy Solutions, 493005-002 Rev 02, 2014-03-06, Chontech mirror, cover, Table 25 p. 79, Tables 26–29 section and Figure 33 p. 82 | Exact manufacturer designation. Specifications and operating limits only in inspected section. All rights reserved. |
| S-0129 | Q2.5 | Lemonergy secondary extract, HYDRA, Corvus Energy/SINTEF 2024 v1.0.0, introductory paragraph and dataset metadata, retrieval listed 2026-11-11 | Incompatible LG INR18650-MJ1. CC BY 4.0 listed for these data. |

## Eligibility matrix

| Mandatory item | Status for REF-03 | Basis |
|---|---|---|
| Manufacturer and model | Supported | S-0128 cover and Table 25 identify A123 APR18650M1-A, Nanophosphate, nominal 3.3 V and 1.1 Ah. |
| Maximum cell diameter and length | Unknown pending drawing verification | S-0128 Figure 33 extract gives 18.20 ± 0.20 and 64.95 ± 0.20. Interpreted in mm the upper values 18.40 and 65.15 fit 18.6 and 65.2. Units and tolerances need visual confirmation. |
| Complete envelope and common electrical terminals | Unknown | Bare cell drawing only. No regulated assembly dimensions or output boundary evidenced. |
| Measured 2.16 W constant power at nominal 25 °C | Unknown | S-0128 limit tables do not establish this test. S-0122 and S-0124 curves are incompatible on load, temperature and model. |
| V and I versus time or power versus time | Unknown | No accessible matched series identified. The data listings S-0126 and S-0129 concern other cells. |
| Compatible measured cutoff | Unknown | S-0128 Table 25 specifies 2.0 V as a recommendation. No matching observed endpoint. |
| Conditioning and state of health | Unknown | No matching sample history or initial health documented in these extracts. |
| Uncertainty or replicates | Unknown | No uncertainty or replicates tied to a qualifying trace. |
| Computational reuse | Unknown | No matching trace and permission pair. Licences for the excluded cohorts do not apply. |

Before qualification, confirm the drawing from a verifiable edition and
obtain a licensed series with the complete service metadata. Keep regulated
output separate from cell-terminal results.
