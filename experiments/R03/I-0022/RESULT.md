# R03 · I-0022 · HYDRA programme definition confirmed

Both lanes exhausted the frozen queries at one and two results. The [original codebook](https://zenodo.org/api/records/13318553/files/readme.txt/content) defines `discharge_prate` as fixed discharge power normalized by nominal cell energy, and depth as normalized discharge energy. The independently obtained codebook hashes agree. The [original condition row](https://zenodo.org/records/13318553/files/metadata.csv?download=1) links MJ1-028 to device 240022, unit 6, channel 4, test 2818574758, shallow cycle steps 29–32, 0.25P and depth 0.2.

The programme definition and mapping are consistent with the step-31 power plateaus decoded in [I-0021](../I-0021/RESULT.md). The codebook inspected here does not give the numeric nominal energy used for that setting or an authoritative step-specific command and endpoint. The secondary check-up documentation maps step type 8 to constant-power discharge. Keep this reading level distinct from the original metadata. Do not recover a presumed programmed normalization from an observed plateau. Ambient and the matched full-discharge cutoff remain unknown. Evidence supports a qualified partial-method lead with outstanding B fields. R03 remains blocked at 3/12.

| Report | SHA-256 |
|---|---|
| [Primary log](primary/hits.csv) | 05ee3bde989b6fb7c7de462fd0e32b8fc6a6be1638b49c4d748a8cee03a124eb |
| [Primary notes](primary/sources.md) | 80df75acc34f0e3f9f35434f0b2689a46cf7f42edc748e58a050b24ee96dbe74 |
| [Repeat log](repeat/hits.csv) | f1f7dbcf235e6920577f0d94fa9ded9a6ef1bd64dee220288d0f085c3dc2b9d7 |
| [Repeat notes](repeat/sources.md) | 37058e6ad072e12d886903c39f925f3eec6c91b786f1dc4e4e4f8ed11a16ca1e |

Original codebook SHA-256 `1f37003f104dc840f75ae6f93acd973493108472607507235f2af803d71d1a08`. API response bytes differ from I-0020 despite matching DOI, version and licence.
