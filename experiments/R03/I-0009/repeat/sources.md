# I-0009 · Repeat NASA companion-data screen

**No A, B or calibration-ready companion identified.** The 2021 report
matches the requested test. Companion availability remains unknown because
the landing page could not be inspected. This is a bounded negative search
result with an access gap.

## Coverage and access

Independent repeat under [d9c5859](../PROTOCOL.md), prior exposure to the
[I-0005 summary](../../I-0005/RESULT.md) and inherited eligibility rules.
No primary report read. UTC start times on 2026-12-12 below. Both literal
searches used web.run medium responses without date restriction. Index
version unknown. [hits.csv](hits.csv) lists every screened rank and URL.

| UTC | Request | Result |
|---|---|---|
| 10:55:06 | [NASA NTRS 20210024704](https://ntrs.nasa.gov/citations/20210024704), Y1, direct required open | U. web.run inaccessible twice. Direct HTTPS timed out twice on reads at 12 and 20 s. Repository attachment listing unknown. |
| 10:55:07 | `site:ntrs.nasa.gov "M35A" "Strategic Reserve" discharge` | First five URL hits opened, two distinct PDFs. |
| 10:55:09 | `site:data.nasa.gov "M35A" discharge` | Exhausted at zero, explicit empty result. |

Both downloads were ranked PDFs, retrieved in memory with Python
urllib.request using ranks 1 and 2 without page fragments. I checked
SHA-256, page count, PyMuPDF `embfile_names()` and URI entries from
`get_links()` across pages. Both returned empty embedded-file and URI
lists. No direct dataset attachment was exposed there. This check covers
the PDFs only. No raw-data redistribution or trajectory reconstruction.

| Group | File and reading depth | Bytes | SHA-256 |
|---|---|---:|---|
| Y1 | NTRS 20210024704, Eric Darcy, NASA-JSC, 2021 workshop posting, 41 pages, selected page extracts and file metadata | 3958365 | `53026ece0114e04c767fae0459f1eb50352cae08ece4f5f732c050ff29cd40c5` |
| Y2 | NTRS 20240014385, Ruth Young and Eric Darcy, NASA-JSC, delta OCV and defects presentation, edition unknown, 27 pages, selected page extracts and file metadata | 761249 | `cf50ac41472b444196d625e139b74710528f7e5105f438bcbee049085d164468` |

## Evidence and limits

- **Y1, rank 1, slide 10.** Digest matches the 2021 attachment in I-0005.
  The SRI discharge temperature plot identifies Molicel INR18650-M35A,
  legend #06T05, 25 °C voltage and temperature traces. Axes are discharge
  capacity (Ah), cell voltage (V) and temperature (°C). The caption
  specifies 0.35 A discharge to 2.5 V at this temperature. This is a
  fixed-current cell experiment. Charge conditions are described but
  complete prior history, state of health, lot/revision mapping and
  observed cutoff record remain unknown. Three cells are mentioned.
  Separate replicate time series and measurement uncertainty are unknown.
- **Y1, ranks 3–5.** Slide 33 shows quantities by cycle, slide 19 compares
  open-circuit voltage distributions and slide 24 shows cell wall thickness
  for Cell 1. No basis to map that specimen to #06T05. These page fragments
  are one report, without independent replication.
- **Y2, rank 2, cover and slide 4.** M35A appears among reserve cell
  designs. This does not identify a companion run or supply a power series.
  No separate repository landing listing inspected for this different record.

The retrieved material is incompatible with both constant-power categories
at the cell boundary. No regulated-output measurement, converter losses or
complete assembly geometry are established. Maximum dimensions for the
specific tested sample revision remain unknown here. For calibration the
test label, ambient condition and quantities are useful, but a sampled time
column, synchronized voltage and current records, first and last records,
and computational reuse terms for a companion dataset remain unknown.
Neither PDF established a raw-data licence. No inference of rights from
public accessibility. The gate stays blocked.
