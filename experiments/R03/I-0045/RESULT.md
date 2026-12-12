# I-0045 · NASA transport failure

The [protocol](PROTOCOL.md) was frozen at 3ec3c99. The first request asked for bytes 89781874–89847430. The client raised URLError before a verified response. No ZIP bytes or catalogue were recorded. The archive transport error is captured without its full URL, so signed redirect parameters are excluded. The protocol allowed no retry within this attempt. [Capture](runs/primary.stdout) · [Error](runs/primary.stderr)

The earlier 206 metadata response remains evidence of the public endpoint's range capability at the time of that probe. This failed run leaves the catalogue and cell-path hypotheses unresolved. A new attempt should start with the exact ZIP end record and use an explicit shorter fallback transport if available through the public entry point.
