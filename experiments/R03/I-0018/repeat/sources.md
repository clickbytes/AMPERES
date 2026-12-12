# I-0018 · Independent HYDRA-MJ1 screen

**No A, verified B or calibration-only trace identified.** The manifest
gives file and test identifiers for a potential method lead. The raw
header, endpoint, clock and power setpoint in watts remain unverified.
There is a file-level locator. Whether the referenced records constitute
a usable trace remains unknown. No substitution for REF-03.

## Access ledger

I followed [the frozen limits](../PROTOCOL.md) independently. UTC on
2026-12-12. I used the anchor and two first-level links. No original
release attachment was visible to follow. No searches, inferred download
URLs, archive downloads, scoring, fitting or raw-data redistribution.

| UTC | ID and URL | Reading level and access |
| --- | --- | --- |
| 11:13:40 | Y1 [Lemonergy overview](https://lemonergy.com/data/ageing/hydra-mj1-2024/) | Web extract. Opening summary, programme and cell tables, column definitions, reduction method, caveats and attribution. |
| 11:13:46 | Y2 [Lemonergy manifest](https://lemonergy.com/data/ageing/hydra-mj1-2024/manifest.json) | Web extract truncated in the source file list. |
| 11:13:46 | Y3 [Zenodo 13318553](https://zenodo.org/records/13318553) | Title only. The combined preview returned no record body. |
| 11:14:00 | Y3 same URL | One focused retry returned inaccessible. No release file list, licence panel or condition links inspected directly. |
| 11:14:17 | Y2 same URL | One direct HTTPS retrieval. Parsed JSON and inspected metadata and selected file entries. 23,771 bytes, SHA-256 `a5645f3fe83f400d9f0d80f1865d0d9e4d2263f1d32ff139665fbd9b0430386c`. |

Y2 was the only response obtained as file bytes. All three records point
to one lineage. Y1 and Y2 identify Thorbjørnsen, Bakdi, Kandepu, Mousteau
and Clark, Corvus Energy and SINTEF, EU HYDRA, 2024, version 1.0.0,
DOI `10.5281/zenodo.13318553`. Y2 schema 1, dataset `hydra-mj1-2024`,
records retrieval on 2026-11-11 and attributes CC BY 4.0 to the original
release. Y1 gives the same terms for its own reduction. Those rights
are reported secondarily for the raw files. Direct confirmation unavailable.

## File identity and selection

Y2 `cells`, `batches` and `source_files` describe LG INR18650-MJ1,
32 cells, 26 programmes per Y1. No condition was verified eligible.
For traceability, the following are manifest locators only. No raw
specimen was selected as qualified.

- The first lexicographic programme label has 20% depth of discharge,
  3.80 V upper limit, charge 0.25C, discharge 0.25P. Its sole reported
  specimen MJ1-028 maps to `INR18650_MJ1_12.parquet`, test 2818574758.
- The first lexicographic specimen MJ1-010 maps to
  `INR18650_MJ1_01.parquet`, tests 2818574758 and 2818575072.
  MJ1-011 maps to `INR18650_MJ1_02.parquet`, tests 2818574758,
  2818574768, 2818574815 and 2818575071. They share a 40% depth,
  3.80 V upper limit, charge 0.50C, discharge 0.75P programme with
  MJ1-020. Test IDs recur across cells. Neither sample independence
  nor like-for-like check-ups follow from a shared condition.

## Eligibility and limits

| Field | Evidence |
| --- | --- |
| Load and boundary | Y2 `cells.test_conditions`, `columns.batch` and Y1 `shallow_cycles` describe shallow cell cycling with CC-CV charge and constant-power discharge to selected depth. P is relative to nominal energy. No verified 2.16 W run to compatible cutoff. No regulated output, auxiliary or conversion ledger. |
| Clock and channels | Y1 column definitions and Y2 `method` describe one reduced row per check-up. Days locate check-up onset. Ah, Wh, current maximum in A and voltage extrema in V are summaries. No synchronized raw t,V,I or t,P with confirmed units and start/end records available here. |
| Ambient and geometry | Y1 caveats and Y2 `cells.test_conditions` report no temperature setting and an empty temperature channel. A 25 °C condition is unknown. Same-revision maximum diameter and height are unknown. |
| Conditioning and health | Y1 describes check-ups roughly every 500 equivalent full cycles and several discharge modes including 0.1 A, 0.7 A and CC-CV to 2.5 V. Check-ups exclude shallow constant-power cycles. Nominal 3.5 Ah comes from a library reference. Initial state, sample revision, rest history, health and matched cutoff remain unresolved. |
| Quality and uncertainty | Y1 flags spreadsheet date conversion of step ranges in metadata.csv and differing MJ1-011 check-up modes. Y2 describes step counters wrapping at 255. No verified instrument bounds or independent matched replicate traces. |

The summary tables are incompatible with time-series use. The original
files remain unresolved for methods and calibration. Missing evidence
within this access budget cannot establish absence elsewhere.
