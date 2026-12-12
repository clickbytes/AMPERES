# I-0006 · Primary screen

**No A or B identified.** Ten ranks gave eight incompatible records and
two unresolved catalogue views. Grouping VARTA's locales gives nine source
groups, eight C and one U. The prediction of a B lead failed in this screen.
This result concerns only the returned records. It cannot establish that
the repositories lack such data.

## Search ledger

I ran the four [frozen](../PROTOCOL.md) queries once each in order, one
literal string per medium web.run call, without a date filter. No other
queries. All times are UTC on 2026-12-12. Index version unknown. I did
not consult the repeat screen. The [ranked log](hits.csv) has one row
per actual hit. A zero-result response is an exhausted query.

| Query | Start | Ranks screened |
| --- | --- | ---: |
| `"18650" "constant power" discharge dataset site:zenodo.org` | 10:48:14 | 0 |
| `"18650" "constant power" discharge dataset site:data.mendeley.com` | 10:48:15 | 0 |
| `"P30B" "constant power" discharge raw dataset 18650 -site:molicel.com` | 10:48:18 | 5 |
| `"18650" "2.16 W" discharge voltage current time dataset` | 10:48:19 | 5 |

Reading level is web text extract for each inspected page except the
two VARTA snippets below. I followed one relevant direct file link from
S-0146. No other direct single-cell constant-power dataset link was
identified in the inspected sections. No original file bytes were
downloaded for hashing. No raw-data redistribution or integration.

For **every record**, the dataset release, individual sample and run IDs,
computational reuse licence for a trajectory, and measured time series
with units remain unknown. Document versions below describe publications.
No eligible raw header or endpoint was accessible. I checked the headers
and endpoints of the relevant summary tables separately.

## S-0146 — P30B retail page and manufacturer source

Q3 rank 1, [18650BatteryStore](https://www.18650batterystore.com/products/molicel-p30b-18650-3000mah-36a-battery), undated, **C**.
The same lineage appears in I-0004 as S-0095 and S-0091. The source [1]
link opens the [Molicel data sheet](https://cdn.shopify.com/s/files/1/0481/9678/0183/files/Product-Data-Sheet-of-INR-18650-P30B-80111-2.pdf?v=1792395711),
version 1.0, page 1 header, physical characteristics and version footer.
The retailer dates its retrieval to 2026-10-19. Model INR-18650-P30B,
diameter 18.6 mm maximum and height 65.2 mm maximum are supported.

- Figures 3.1 and 3.2 list voltage in V at delivered capacity in mAh.
  The first column represents zero delivered capacity. The final fields
  contain mAh and V. These digitized constant-current curves at 23 °C
  end at 2.50 V except the 30 A trace ending at 3.00 V.
- Figure 6.1 contains the 100 W cell test at 23 °C. Its rows report
  percentage capacity at cycle counts 100 through 500. The stated
  2.5 V endpoint and 80 °C thermal condition concern that program.
  Neither table supplies time within a discharge, measured terminal
  power versus time or an identified sample. Chart-reading uncertainties
  are separate from matched trace uncertainty.

## S-0147 — Motorcycle design handbook

Q3 rank 2, [Marko Kasurinen, JHC Ukkonen](https://jhcworks.fi/ukkonen/),
revision 1.2, 2026-10-16, **C**. The drive data table on pack power
plateau describes 93–101 kW over a speed range. The cell documentation
entry under 04 Kennodatalehdet identifies P30B for comparison with
21700 designs. A traction pack operating region is incompatible with a
single-cell constant-power test.

## S-0148 — Pack calculation guide

Q3 rank 3, [Aziz Bench](https://azizbench.com/guides/diy-18650-battery-pack/), 2026-11-09, **C**.
Cell selection table, P30B and M35A rows and following 10S3P example.
The current ratings and calculator examples describe design assumptions.
The paragraph on changing current under constant power gives no measured
setpoint series.

## S-0149 — Consumer selection article

Q3 rank 4, [Keku](https://www.powertoolcell.com/blogs/blog/18650-battery-rechargeable-guide), 2026-01-02, **C**.
The 30 W flashlight example estimates current using nominal voltage.
The manufacturer discussion mentions P30B in a sales comparison. Neither
identifies an experimental run.

## S-0150 — P50B forum discussion

Q3 rank 5, [esk8.news](https://forum.esk8.news/t/molicel-inr-21700-p50b/81162?page=5), page 5,
posts 84, 91 and 93, May 19 and 24, 2024, **C**. Constant power is
discussed qualitatively in a 21700 thread. P30B appears in availability
and sample discussion without a linked qualifying run.

## S-0151 — Portable speaker thesis

Q4 rank 1, [Markus Saviaro, KTH via DiVA](https://www.diva-portal.org/smash/get/diva2%3A1217278/FULLTEXT01.pdf#page=41),
2018, **C**. Title page and section 3.1.1, equations 29–30.
Two series cells supply an amplifier. The 2.16 W is an output estimate
at the speaker load derived from impedance and current.

## S-0152 — VARTA design library

Q4 ranks [2](https://www.varta-ag.com/uk/industry/service/downloads) and [3](https://www.varta-ag.com/ru/industry/service/downloads),
VARTA AG, undated, **U**. The UK page returned a CAPTCHA twice and the
Russian page was inaccessible twice. Only indexed snippets were readable.
The CellPac LITE design library lists matching identifiers including
56637201016 and 56637502016. I grouped these catalogue views without
claiming byte equality. File contents and compatibility remain unknown.

## S-0153 — S6 lighting specifications

Q4 rank 4, [Dongguan Zhaoliang](https://yblight-global.com/index.php?id=76), undated, **C**.
S6 table, battery type, input/output and color temperature rows. Two
18650 cells are listed. The 2.16 W is a warm-light mode rating. The
separate 5 V output specification provides no regulated discharge trace.

## S-0154 — Robot power calculation

Q4 rank 5, [Filo](https://askfilo.com/user-question-answers-smart-solutions/a-4-wheeled-robot-is-built-using-a-raspberry-pi-pico-wh-as-3132363030373335), updated 2024-10-06, **C**.
Question statement and per-motor power calculation. The exercise assigns
2.16 W to each of four motors powered via a driver from three series
cells. The stated power is an assumed load.

## Boundary and eligibility

Only the P30B manufacturer lineage here verifies candidate identity and
both maximum dimensions. M35A ratings in S-0148 do not supply test data.
No exact APR18650M1-A trace was identified. At **cell terminals**, S-0146
fails both the setpoint and ambient requirements. The **regulated-device
output** would require separate output measurements and a complete device
envelope. None was established. Motor, amplifier and lighting ratings
cannot bridge these boundaries.

For all three candidates a compatible measured cutoff, preparation,
health, replicates or uncertainty at the requested duty and permitted
reuse remain unknown. The unresolved catalogue is no evidence for or
against compatibility. No matched Wh or control selection follows.
