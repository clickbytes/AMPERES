# I-0030 · LG M50T directory inspection

The [frozen protocol](PROTOCOL.md) was committed at ce73bb9 before contacting the file endpoint. The primary Python 3.14.7 run exited zero. Two HTTP 206 responses supplied 299,882 bytes in total, within the 4 MiB limit. The directory EOCD and record traversal agreed on 1,056 entries. The name filter found 865 CSV paths containing RPT. The captured examples include the 0.1C voltage curves for experiment 5 cell A and identify both RPT0 and the known faulty RPT4 by name. Candidate mapping is supported at the filename level.

The endpoint returned neither ETag nor Last-Modified. The range hashes in [stdout](runs/primary.stdout) identify the received bytes. Consistency of the overlapping ranges was not compared by the frozen implementation. The whole archive's published MD5 remains unverified. No entry contents were fetched. Independent review, column checks, trace completeness and sample selection remain open. Format 21700 and the documented current programme keep this method lead outside R03 acceptance.

The local capture audit confirmed empty stderr, recorded exit zero, agreement of directory size and hash with the second response entry, and the total transfer recorded above. Captured stdout SHA-256 is `eba21a2d660db62b0ae1e31647d5a274ea9b1d79e9fa2fb8e0e6cad3342532ea` for the original Windows stream bytes.
