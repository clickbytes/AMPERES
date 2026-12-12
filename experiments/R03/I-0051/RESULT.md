# I-0051 · Transport failure before duration prediction

The [protocol](PROTOCOL.md) was frozen in 3082f98. The run exited 1 with a transport URLError on the first NASA archive request. It did not emit a prior-capacity record, a prediction or an assessment. No RW19 numerical values were inspected. The synthetic integration fixture had passed before this run. [Capture](runs/primary.stdout) · [Error](runs/primary.stderr)

The prospective prediction remains untested. Preserve this failed run and use a separate iteration to change transport or consolidate retrieval across specimens.
