# Reference evidence handoff

The [source and condition inventory](REFERENCE_CONDITIONS.csv) is an exploratory index of reviewed leads, not a validation split. Paths in its last column start at the repository root. Filter by role and disposition, then group copies using evidence_group. A source may have multiple profiles or specimens. The register keeps broad collection rows where a specimen-level record is unavailable or outside the target. Unknown means the field was not established for a qualifying trace in this review. A recorded cutoff describes the source and still needs compatibility review. Do not treat rows as independent trials or convert a count of populated fields into a score.

Prioritize the anchor and ask which measured powers and ambient setpoints exist. Check the same list against both control roles before requesting outcome files. Record negative replies and access limits as such. Keep specimens and derived copies together when proposing calibration and validation groups. See [the full work order](ATLAS_RESEARCH_REVIEW.md).

The [R03 gate](../ROADMAP.md) requires matched measured traces. The [trace draft](TRACE_VALIDATION_DRAFT.md) sets out the data needed before a validation freeze. The following requests can be used to identify existing records. No requests have been sent.

| Candidate | Direct question for the data holder | Evidence already inspected |
|---|---|---|
| REF-01 Molicel P30B | Are complete constant-power discharge time series at 2.16 W and nominal ambient 25 °C available with reuse terms? If not, what measured powers and ambient conditions are available? | [Reference screen](../experiments/R03/I-0004/RESULT.md) and [repository-first screen](../experiments/R03/I-0006/RESULT.md) |
| High-energy Molicel M35A | Is there a raw companion to test #06T05, or a separately documented constant-power programme? Is the sample tied to a manufacturer revision and drawing? | [M35A dimensions](../experiments/R03/I-0005/RESULT.md) and [NASA record](../experiments/R03/I-0009/RESULT.md) |
| Alternative Lithium Werks M1B | Is there a direct condition-to-run map for the cited specimen files with ambient, test mode and access through the original release? | [UConn lineage](../experiments/R03/I-0012/RESULT.md) |
| Alternative LG MJ1 HYDRA | What numeric nominal energy and time convention define 0.25P for MJ1-028? Which settings map to step type 8 and step 31, what terminates that step, and what temperature does the recorder channel measure? | [Sample decode](../experiments/R03/I-0021/RESULT.md) and [programme definition](../experiments/R03/I-0022/RESULT.md) |

For any available data, request the immutable file or release, matching model/revision, specimen and lot IDs, ambient setpoint, conditioning and state of health, start and stop definitions, terminal boundary, timestamps and power or synchronized voltage/current, instrument uncertainty or repeats, and reuse permission. Keep the two existing alternatives as sourcing leads. Existing recorded nonmatching profiles can assist with method checks in a separately frozen study. The [method review](REFERENCE_METHOD_LEADS.md) tracks which model comparisons have already used those records.

## What can be scored today

| Candidate | Observed profile and access | Geometry evidence | Qualification blocker |
|---|---|---|---|
| P30B | Manufacturer constant-current curves at 23 °C and a separate 100 W cycle summary. The [Lemonergy record](../experiments/R03/I-0029/CATALOGUE_FOLLOWUP.md) digitizes the same datasheet. No qualifying timestamped trace or corresponding reuse grant surfaced. | Bare-cell maxima 18.6 × 65.2 mm. The bounding cylinder is 17.7159 cm³. | Complete matched time series and thermal condition |
| M35A | NASA test #06T05 shows a 25 °C discharge at 0.35 A versus capacity. Public presentation only. | Bare maxima at the same limits. Confirm trace-to-revision link before applying them to measured specimens. | Raw time series under the matched power, linked to revision and preparation |
| M1B | UConn catalogue names 64 specimens and CC BY 4.0. Two candidate archive member paths located. | Two [sheet editions](../experiments/R03/I-0027/RESULT.md) fit as bare cells. The cohort-to-revision link is unverified. | Accessible raw runs and verified programme, ambient, cutoff and revision |
| HYDRA-MJ1 | Two bounded shallow-cycle intervals from one specimen near −3.19 W. Original release CC BY 4.0. Recorded power and energy are internally consistent. | Manufacturer maxima for the corresponding revision unverified. | Exact programmed watts, step termination, ambient and matching full-duty trace |

None of these profiles qualifies under the current R03 matched-service criteria. A bare maximum at the prescribed envelope leaves no guaranteed extra radial or axial clearance. It supplies neither an internal free-volume measurement nor fit for a converter-equipped package. Set the common electrical boundary before selecting traces and keep cell-only and regulated-device measurements separate. Measured reference Wh and dependent indices remain undefined.

The [NASA RW17 and RW18 audit](../experiments/R03/I-0050/RESULT.md) provides separate constant-power electrical controls at 15 W. The RW18 temperature channel is unusable, and neither trace measures the specified 2.16 W service. The [research iteration review](ITERATION_REVIEW_2026-12-12.md) links the necessary qualifications and model comparisons.

The [UConn–MathWorks second-life record](https://digitalcommons.lib.uconn.edu/reil_datasets/3/) describes a separate cohort of 108 commercial LithiumWerks 18650 LFP/graphite cells and states CC BY 4.0. Its first-life discharge programme uses constant current at 2C–4C. Its reported second-life cycling uses 0.5C, and the RPT uses constant-current and pulse steps. The public entry does not resolve the exact model suffix or a matched constant-power run. Keep this cohort separate from the 64-cell Nowacki archive. Metadata only, no archive download.

The public [RPT note link](https://digitalcommons.lib.uconn.edu/cgi/viewcontent.cgi?article=1002&context=reil_datasets&filename=0&type=additional) was inaccessible through the indexed browser view and returned HTTP 403 to a direct bounded request. A follow-up search using the named cohort and APR18650M1B did not confirm the exact part suffix or ambient setpoint. These items remain unknown for the 108-cell cohort. No archive or data-holder request was sent.

## Draft message for the anchor

Hello,

We are looking for existing discharge records for the INR18650-P30B for a computational comparison. Do you have a complete discharge time series at constant 2.16 W and nominal ambient temperature of 25 °C? If no record matches those conditions, a list of the power profiles and temperatures you have measured would help us decide whether another published record is relevant.

For a candidate dataset, could you share the file or a stable link, specimen and datasheet revision, conditioning and state of health, terminal boundary, cutoff, time and voltage/current or power, uncertainty or replicate information, and terms for computational reuse? We are requesting existing records only.

Thank you.
