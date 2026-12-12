# I-0022 · HYDRA setpoint provenance, repeat

**The shallow discharge programme uses constant power. The exact watt
setpoint remains unknown.** The original codebook links the programme
to a cell's nominal energy. It does not supply the numerical energy used
by the controller or identify the discharge instruction within steps
29–32. Neither A nor B is established.

## Search and access

I followed [c65c7f0](../PROTOCOL.md) independently of the primary screen.
I had previously audited [I-0021](../../I-0021/RESULT.md) and wrote its
repeat script and the earlier range reader. The two literal medium
web.run searches without date filters are in [hits.csv](hits.csv).
Q1 exhausted at one hit and Q2 at two. Both returned Y1, opened once.
Timestamps below are UTC on 2026-12-12. No measurement data requested,
no further searches and no contact.

| ID | UTC | Source and reading depth |
|---|---|---|
| Y1 | 11:25:31 | [Lemonergy HYDRA](https://lemonergy.com/data/ageing/hydra-mj1-2024/), secondary extract, revision 2e213cf. Cell table MJ1-028, CSV definitions batch and shallow_cycles, attribution. |
| Y2 | 11:25:31 | [Lemonergy wiki](https://lemonergy.com/wiki/open-battery-datasets/), secondary extract, HYDRA LG MJ1 cells, programme and data caveats. Source retrieval reported 2026-11-11. Same lineage as Y1. |
| Y3 | 11:25:13 | [Zenodo API](https://zenodo.org/api/records/13318553) required anchor. Web open inaccessible. Sole HTTPS retry 11:25:23 succeeded. Metadata extract, file list, licence, DOI and description. |
| Y4 | 11:25:37 | [Original dataset](https://zenodo.org/records/13318553) linked by Y1. Web open inaccessible. Sole HTTPS retry 11:25:45 succeeded. HTML file link extract. |
| Y5 | 11:25:52 | [metadata.csv](https://zenodo.org/records/13318553/files/metadata.csv?download=1), original metadata, header and MJ1-028 line 44, direct success. |
| Y6 | 11:25:52 | [readme.txt](https://zenodo.org/records/13318553/files/readme.txt?download=1), original codebook full text, lines 1–34, direct success. |

Y3–Y6 represent one release, Thorbjørnsen, Bakdi, Kandepu, Mousteau and
Clark, HYDRA, Corvus Energy and SINTEF, DOI 10.5281/zenodo.13318553,
version 1.0.0, 2024-08-19, CC BY 4.0. Y5 and Y6 are the two original
documentation files identified in the API and linked from the record.
Only indexed extracts were available for Y1 and Y2.

| ID | Bytes | SHA-256 of retrieved response |
|---|---:|---|
| Y3 | 13372 | `d96c11d8889f5a75089f41fe3a93f7b3db51eb40ce47170cd5fa577cb5b95adb` |
| Y4 | 188809 | `4ed661ba8baf6fd44fc7dac77467a8a2b5eb9d0f3d6ebdb88ee6635db49fc359` |
| Y5 | 6246 | `25a87b2d9ac8f5504e930df89b238c82a4217437da6bd91a38f3a9573da07d38` |
| Y6 | 1680 | `1f37003f104dc840f75ae6f93acd973493108472607507235f2af803d71d1a08` |

The API response digest differs from [I-0020](../../I-0020/runs/decode.stdout).
Both identify the same DOI, edition and licence. Byte identity of the API
responses is unconfirmed. Y5 matches the earlier S-0190 digest.

## Field judgments

| Field | Lead type | Evidence and limits |
|---|---|---|
| Specimen and test | Primary | Y5 line 44 gives 18650-LG-3500-MJ1-028, serial 28, device 240022, unit 6, channel 4, test 2818574758. Y6 lines 1 and 20–25 scope these identifiers. |
| Shallow-cycle steps | Primary | Y5 line 44 cyc_step_id 29–32 includes 31. Y6 lines 10 and 33 identify instruction numbers and shallow-cycle ranges. |
| Programme and rate | Primary | Y5 line 44 discharge_prate 0.25 and Y6 line 30 establish constant power relative to nominal cell energy. |
| Numerical nominal energy and watt setpoint | Unknown | Dimensionally, discharge power magnitude in W equals the rate expressed in h⁻¹ times nominal energy in Wh. Interpreting 0.25P on a one-hour basis would give 0.25 × E_nom[Wh] in W. Y6 supplies the ratio, but no explicit time convention, numerical E_nom or defining voltage. No substitution from catalogue Ah or observed power. |
| Specific control instruction | Secondary | Y1 shallow_cycles maps type 8 to constant-power discharge. I-0021 observed type 8 on step 31. Y6 does not decode type 8 or assign it to 31. |
| Intended depth and upper voltage | Primary | Y5 line 44, Y6 lines 27–29. Energy depth 0.20 relative to nominal energy, shallow upper limit 3.8 V and charge rate 0.25C. Upper voltage does not define nominal voltage. |
| Step-31 actual stop and cutoff rule | Unknown | No step-specific termination condition, observed trigger or cutoff voltage identified in Y5–Y6. |
| Check-up cutoff transfer | Incompatible | Y1 and Y2 separate periodic full check-ups from shallow cycles. Their 2.5 V check-up endpoint cannot be assigned to this discharge. |
| Measurement subject | Primary | Y6 lines 20–25 and 30 identify a cell and cycler channel. |
| Exact electrical port and regulated output | Unknown | No terminal placement, converter or regulated-output evidence in the inspected documents. |
| Ambient | Unknown | No documented nominal 25 °C linked to this run. A temperature column alone cannot identify ambient. |

The signed power summaries in I-0021 are observations. They cannot identify
an exact controller setting or independently confirm a programmed endpoint.
