# Research graph

[graph.json](graph.json) encodes 12 fixed stage gates, branch hypotheses and dependencies. All planned. Only an independently reviewed frozen experiment can mark a gate accepted. No runtime scheduler is implemented. Use ROADMAP.md for human-readable acceptance gates.

## Simulation and inference

The [work graph](SIMULATION_PLAN.md) expands those gates into tasks. Its arrows describe required inputs. The [physical graph](../docs/SIMULATION.md) can contain cycles. Neither graph records completed experiments.

Edit [simulation-plan.json](simulation-plan.json) and run these commands from the repository root with Python 3.10 or later.

```sh
python research/simulation_plan.py --write
python research/simulation_plan.py
```

The first command regenerates the work graph. The second checks task IDs, inputs, acyclicity, agreement of cross-stage dependencies with [graph.json](graph.json) and the generated Markdown. Neither command runs a scientific model or changes a gate.
