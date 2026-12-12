# I-0048 · NASA measurement member transfer failure

The [protocol](PROTOCOL.md) was frozen at 9ede657. The synthetic integration check passed and both catalogue range hashes matched I-0046. The third request, for bytes 155–184 of the RW17 local entry header, failed with URLError before a verified response. The run exited 1. No MATLAB member or measurement sample was read. [Capture](runs/primary.stdout) · [Error](runs/primary.stderr)

The named measurement, nominal-programme agreement and terminal work remain untested. A follow-up may reduce redirect overhead by resolving the public NASA redirect once in memory and reusing that request target under the same ETag and byte bounds. Preserve the interrupted run. No R03 eligibility change follows.
