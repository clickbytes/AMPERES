# R03 · Reference arithmetic passes, measured comparison blocked

2026-12-12 UTC. Six [registered queries](PROTOCOL.md) yielded 30 screened ranks, including duplicate mirrors. **No candidate qualified on the available evidence.** This result concerns the sampled sources. It neither rules out unseen measurements nor disqualifies a cell for other services.

| Candidate | Eligibility finding | Evidence |
| --- | --- | --- |
| REF-01 Molicel P30B | The bare cell fits at its stated maxima. Current-controlled curves at 23 °C and a 100 W cycle series cannot provide the requested 2.16 W delivery at 25 °C. | [Hits](REF-01/hits.csv) · [evidence](REF-01/sources.md) |
| REF-02 Panasonic NCR18650GA | The with-tube length maximum is 65.30 mm, exceeding the 65.2 mm envelope by 0.10 mm. A particular specimen might be shorter. The rate curves hold current fixed. | [Hits](REF-02/hits.csv) · [evidence](REF-02/sources.md) |
| REF-03 A123 APR18650M1-A | A reported designation is insufficient to confirm geometry and the required service. M1B curves were excluded. | [Hits](REF-03/hits.csv) · [evidence](REF-03/sources.md) |

## Coordinator review

I checked all six query strings, dates, source links to the register and the five ranks per query. I independently checked the P30B physical table and NCR18650GA drawing and discharge captions. The first page of the older M1 document omits the required suffix. The M1A filename at REF-03 first query rank 2 leads to M1B specifications. Independent attempts to verify S-0128 failed on web access and certificate validation, including a second reviewer's retries. Leave its dimensional eligibility unknown. No series was integrated or converted from a different duty. The incompatible curves support H1, and access and metadata leave H2 gaps. H0 fails for this set.

## Arithmetic and reproduction

[Both calculations](arithmetic.py) agree within the frozen tolerance on all ten entries. The cylinder occupies 17.7159 cm³. Nominal energy of 10.8 Wh corresponds to 609.6 Wh/L under that convention. The idealized paired electrode example gives 465.874 Wh/kg. [Independent review](arithmetic-review.md) distinguishes printed precision from a stored binary floating-point value. None is matched measured delivery.

Protocol 52e2a5a, [seal](inputs.json) b92d9c8. The coordinator ran `python -B experiments/R03/I-0004/capture.py` from the repository root and preserved [both identical results](runs/manifest.json) and [full arithmetic](runs/first.stdout). The four shared inputs were hashed from Windows CRLF working files. Their Git blobs use LF. The [archive checker](../../../research/check_evidence.py) verifies both forms explicitly. To inspect the calculation without overwriting evidence run `python experiments/R03/I-0004/arithmetic.py`.

The next attempt needs an envelope-compatible high-energy comparator and compatible traces with documented conditioning, health, uncertainty, time base and permission for computational reuse. Establish the electrical boundary before selecting any curve. Leave the reference denominator unset.
