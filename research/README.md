# Research graph

[graph.json](graph.json) encodes 12 fixed stage gates, branch hypotheses and dependencies. See [status](../STATUS.md) for accepted work. No runtime scheduler is implemented.

## Simulation and inference

The [work graph](SIMULATION_PLAN.md) expands those gates into tasks. Its arrows describe required inputs. The [physical graph](../docs/SIMULATION.md) can contain cycles. Neither graph records completed experiments.

Edit [simulation-plan.json](simulation-plan.json) and run these commands from the repository root with Python 3.10 or later.

```sh
python research/simulation_plan.py --write
python research/simulation_plan.py
```

The first command regenerates the work graph. The second checks task IDs, inputs, acyclicity, agreement of cross-stage dependencies with [graph.json](graph.json) and the generated Markdown. Neither command runs a scientific model or changes a gate.

## Verify the archived pilots

From a full checkout with Git and Python 3.10 or later, run `python -B research/check_evidence.py`. The standard-library checker compares the task graph and R00 tables with their inputs, checks the R01–R03 code and input digests at the recorded Git revisions, verifies both captured streams against their manifests, checks F01/F02, reapplies the R02 comparison and inspects the R03 arithmetic result. Four shared R03 inputs were read with Windows line endings. Their hashes are verified using that representation.

The R03 screening checks also compare the query strings and ranks against both frozen protocols. This command performs no retrieval, training or solver runs. Search rankings can change. Reviews, source interpretations, the physical assumptions and the suitability of reference data still require reading the corresponding studies and decision records. Run the individual capture wrappers only in clean checkouts of their sealed revisions. They preserve existing output directories.
