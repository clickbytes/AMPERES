# REF-01 · Molicel INR-18650-P30B

**Blocked as a matched reference.** The cell identity and maximum envelope
are supported. The screened curves are incompatible with the frozen service.
Access and metadata leave other evidence unknown. Matched delivered Wh
remain null. No curve was integrated, interpolated or copied.

The [frozen protocol](../PROTOCOL.md) specifies the [two queries](hits.csv).
Q1 and Q2 below follow their listed order. Times in the CSV are UTC query
starts on 2026-12-12, also the access date for every record. Each medium
search had one literal query and no recency filter. Five ranks each produced
seven distinct URLs, with two additional direct links inspected. The index
version is unknown. All HTML records below are undated, unversioned extracts
unless specified. Computational reuse permission is **unknown for each
record**. Public display, a citation or a download does not establish a grant.

## Evidence matrix

| Requirement | Judgment | Evidence and scope |
| --- | --- | --- |
| Exact model | Supported | S-0091 header and S-0092 model field agree. No other model substituted. |
| Maximum envelope | Supported | S-0091 physical table and S-0092 maximum fields give 18.6 mm diameter and 65.2 mm height, exactly the limits. |
| Measured constant 2.16 W discharge | Incompatible | S-0091 and S-0095 show constant-current curves and a 100 W cycle series. S-0094 reports capacity at currents. S-0096 remains unknown. |
| 25 °C nominal ambient | Incompatible | S-0091 rate and cycle plots specify 23 °C. S-0094 ambient is unknown. |
| Common electrical terminals | Unknown | Evidence concerns cells. No matched terminal measurements or separately qualified regulated output were identified. |
| Accessible V and I or power versus time to Wh | Incompatible | Capacity and cycle axes in S-0091 and S-0095 and summary values in S-0094 cannot supply the specified trace. Access beyond S-0096 is unknown. |
| Compatible cutoff | Unknown | A 2.5 V endpoint is documented for other tests in S-0091. No matched test with its own cutoff was identified. |
| Conditioning | Unknown | S-0091 gives a charge program for other curves. The matched preparation history is missing. |
| State of health | Unknown | A cycle plot does not specify the health of a sample under the requested service. |
| Uncertainty or replicates | Unknown | No matched replicate IDs or uncertainty found. Different loads are separate conditions. |
| Computational reuse | Unknown | No express permission identified for a qualifying trace in any inspected locator. |

These judgments concern the displayed evidence only. They leave open the
existence of other measurements. No control is qualified by this screen.

## S-0091 — Molicel product data sheet, model INR-18650-P30B

Molicel / E-One Moli Energy, version 1.0, issue date unknown. Manufacturer
PDF, page 1 text and chart-description extracts. The following locations
returned byte-identical PDFs, SHA-256
`9d5dd80c32f2dc7306396e9f3bf2a752fe8ce55a9a78c003a2abd461c9535c7a`.

- [Manufacturer path 1](https://www.molicel.com/wp-content/uploads/Product-Data-Sheet-of-INR-18650-P30B-80111-1.pdf#page=1) · Q1 rank 1, Q2 rank 3. Header, cell characteristics, physical characteristics and version footer.
- [Manufacturer path 2](https://www.molicel.com/wp-content/uploads/Product-Data-Sheet-of-INR-18650-P30B-80111-2.pdf#page=1) · Q1 rank 3, Q2 rank 4. Physical table, both discharge-rate charts and cycle chart.
- [Robu mirror](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2024/01/1-INR-18650-P30B.pdf#page=1) · Q1 rank 4. Physical table and notes under the rate and cycle charts.
- [Shopify mirror](https://cdn.shopify.com/s/files/1/0481/9678/0183/files/Product-Data-Sheet-of-INR-18650-P30B-80111-2.pdf?v=1792395711) · direct PDF link from S-0095, model header and cell characteristics.

The nominal 3.6 V, typical 3.0 Ah and 10.8 Wh and maximum 47 g agree with
the anchor. The rate plot is voltage versus capacity after CC/CV charging,
with current-controlled discharge to 2.5 V at 23 °C. The temperature series
does not supply a 25 °C, 2.16 W trace. Constant power appears in the cycle
plot at 100 W with a thermal cutoff and capacity retention versus cycle
count. It is a different observable and load. The sheet lists 30 A continuous
with a thermal condition. The 36 A web labels below differ in description
and value. No current limit or revised model is inferred from that difference.

## S-0092 — Molicel low-impedance product listing

[Molicel](https://www.molicel.com/product/inr-18650-p30b/) · Q1 rank 2, Q2 rank 1.
Manufacturer extract, same URL as [S-0001](../../../../sources/S-0001.md).
Model, nominal voltage, typical capacity, discharge current, maximum
diameter, height and weight, and datasheet prompt. The 36 A field lacks the
PDF's thermal qualifier. The download form requests details. None were
submitted. The PDF was independently in the ranked results.
SHA-256 `f80dd546dec4b24cac8a0fa8759ae136a954c24c98e59aa2b7a9ba1136d18d6c`.

## S-0093 — Molicel P30B feature page

[Molicel](https://www.molicel.com/inr-18650-p30b/) · Q1 rank 5.
Manufacturer extract, opening product paragraphs and specification bullets
under INR-18650-P30B. These discuss 100 W capability and label 36 A as
maximum. Neither supplies a matched time series.
SHA-256 `6520286ebd6fc80e17d08fcdff91670c94696b1936ff323d7cef8141394fa2e4`.

## S-0094 — LithiumIonFPV test summary

[LithiumIonFPV](https://lithiumionfpv.com/testing/6a541ba9ab754df670fa5cbb) · Q2 rank 2.
Secondary extract, P30B 18650 heading, specifications, test results and
disclaimer. The stated cutoff is 2.5 V. Capacity summaries at 5, 15, 30 and
50 A do not describe the required load. Attribution leads to S-0096.
SHA-256 `318a2a8bdd14e3ff8d6b4c82a539fd7c12630d0c8344ec01abbc63714785814e`.

## S-0095 — 18650BatteryStore P30B listing

[18650BatteryStore](https://www.18650batterystore.com/products/molicel-p30b-18650-3000mah-36a-battery) · Q2 rank 5.
Retailer extract, data source [1] retrieved by the retailer on 2026-10-19,
discharge tables associated with figures 3.1 and 3.2 and cycle test program
notes. The retailer digitized current-controlled curves and a cycle chart
from the manufacturer. Reported Wh at another load and derived tables add
no independent replication. The linked PDF matches S-0091.
SHA-256 `62c9d5f83af6452d434a842b016f79c6852d3996d968b27d40294b6f182b2ea0`.

## S-0096 — BatteryRealData access page

[BatteryRealData / Nelvick Berrios](https://batteryrealdata.com/) · direct
link from S-0094. Landing-page extract, public examples, comparison access
description and newest test runs table. The five visible free examples
omit P30B. The site describes account-dependent access and the table
displayed an access check. No sign-in attempted. P30B record contents,
service compatibility and export rights remain unknown.
SHA-256 `ee71bd379d3129d7f5d40c5ea01e5ebf24617ce02ba85b03089750a47215c727`.

## Retrieval limits

Web extracts supplied the locators. The PDF screenshot requests returned
text links only, including one retry per ranked PDF. No visual verification
of plotted points is claimed. Separate in-memory byte requests supplied
the hashes. Initial certificate validation failed at the four Molicel URLs,
and S-0095 returned HTTP 429. One retry per affected URL via system curl
succeeded. Hashes refer to direct responses, which may differ from indexed
HTML. Duplicate PDF links count as one source.
