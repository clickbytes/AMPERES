# I-0009 · Primary companion-data screen

**No A, B or reusable calibration trace identified.** The 2021 attachment
is the already screened presentation. Its M35A figure matches the requested
test label. None of the five ranked hits identifies a companion data file.
Both returned source groups are incompatible with the required trajectory.
The existence and availability of any undisclosed files remain unknown.

## Search ledger

All access on 2026-12-12 UTC. I opened the [specified NTRS record](https://ntrs.nasa.gov/citations/20210024704)
at 10:54:59 and ran each [frozen](../PROTOCOL.md) query once, separately,
at medium length with no date filter. No other searches or repeat review.
Index version unknown. The [log](hits.csv) records actual ranks only.

| Start UTC | Query | Ranks inspected |
| --- | --- | ---: |
| 10:55:00 | `site:ntrs.nasa.gov "M35A" "Strategic Reserve" discharge` | 5 |
| 10:55:01 | `site:data.nasa.gov "M35A" discharge` | 0, exhausted |

## S-0166 — COTS Li-ion Strategic Reserve Update

NASA Johnson Space Center, Eric Darcy, 2021 NASA Aerospace Battery Workshop,
NTRS 20210024704. I read the catalogue metadata including distribution,
copyright and available downloads. Acquisition date 2021-11-22. The
record lists one STI file, [Cell Strategic Reserve Status - 2021 Workshop Final Posting.pdf](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf).
NASA designates the presentation public and permits public use as US
government work. No reuse grant was found for a separate raw dataset.

I inspected PDF text extracts, the embedded-file list and page URI links.
The 41-page PDF has creation metadata dated 2021-12-02. The direct PDF and
the ranked attachment variant give the same SHA-256 as [I-0005](../../I-0005/RESULT.md),
`53026ece0114e04c767fae0459f1eb50352cae08ece4f5f732c050ff29cd40c5`.
No embedded file or URI annotation was returned. Text extraction locates
the string `06T05` only on page 10.

| Rank and page | Observation | Implication |
| --- | --- | --- |
| [1 · p. 10](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf?attachment=true#page=10) | SRI temperature test, Molicel INR18650-M35A, plot legend #06T05, 25 °C voltage and temperature series | Cell-level graph, 0.35 A discharge to 2.5 V at 25 °C. Axes are discharged capacity in Ah, voltage in V and temperature in °C. |
| [3 · p. 33](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf?attachment=true#page=33) | Cycle trends for eight cells in series at 25 °C and 1.13 A | String-level cycle summaries, different load and boundary. |
| [4 · p. 19](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf?attachment=true#page=19) | Open-circuit voltage comparison and population statistics | The spread is not an uncertainty estimate for the discharge trace. |
| [5 · p. 24](https://ntrs.nasa.gov/api/citations/20210024704/downloads/Cell%20Strategic%20Reserve%20Status%20-%202021%20Workshop%20Final%20Posting.pdf?attachment=true#page=24) | M35A cell 1 wall dimensions | No identified mapping to the requested run. |

Page 10 states that three cells were tested. The graph shows typical
profiles. The identifier and temperature match, but the per-specimen
records, cycle selection and health are unknown. The header describes
charging at the test temperature and a current setpoint for discharge.
There is no synchronized time column, measured current channel, raw
starting or cutoff record, instrument uncertainty or accessible set of
replicate logs. No time reconstruction from capacity was attempted.

## S-0167 — Correlating Cell Failing Delta OCV Testing with Cell Defects

[Rank 2 · NASA NTRS 20240014385](https://ntrs.nasa.gov/api/citations/20240014385/downloads/CorrelatingCellFailingdOCVTestingWCellDefects.pdf?attachment=true#page=4),
Ruth Young and Eric Darcy, NASA Johnson Space Center. PDF creation metadata
dated 2024-11-14, no separate release number identified. SHA-256
`cf50ac41472b444196d625e139b74710528f7e5105f438bcbee049085d164468`.
PDF text extracts, pages 1, 3 and 4, title, outline and reserve inventory.
M35A is listed in the reserve. The subject is open-circuit screening and
defect analysis. No `06T05` in extracted text across 27 pages, no embedded
files or page URI links returned. No separate catalogue listing was
inspected for this PDF. Licence and any unlisted companion files remain
unknown. No matched sample, timed discharge or trace uncertainty identified.

## Limits

The catalogue rendered via the web tool. Two direct byte requests for
its HTML timed out without bytes. The attachment preview failed, then
direct HTTPS retrieval succeeded. A local text display stopped on an
unsupported Unicode character after hashing the PDF. I checked the
relevant pages using the byte-identical ranked attachment with tolerant
text display and compared the indexed extracts. No raw files were copied.

The 2021 cell profile is current-controlled. It cannot verify 2.16 W
constant cell-terminal power or the broader constant-power method lead.
A regulated output would require separate output-port measurements and
hardware accounting. Neither the bare-cell figure nor the string tests
provide those. Calibration-only status is also withheld because a plotted
curve and a nominal current lack the required measured time, voltage and
current records. No matched work, validation or replacement follows.
