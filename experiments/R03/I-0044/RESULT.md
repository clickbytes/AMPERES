# I-0044 · Archive download denied

The [protocol](PROTOCOL.md) was frozen at e97baea. The listed public measurement download returned HTTP 403 to the Python client. It was not a timeout and the protocol's timeout recovery did not apply. The run exited 1 before reading any archive or comparing hashes. [Captured stderr](runs/primary.stderr)

The public list remains available and supports existence, declared size, license lineage and metadata hash only. Access to the actual bytes and the filename prediction remain unresolved. No R03 eligibility inference follows.
