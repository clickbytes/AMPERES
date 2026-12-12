"""Check the draft work graph against the research gates and render its Markdown."""

import argparse
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "SIMULATION_PLAN.md"


def validate(nodes, stages):
    gates = {s["id"]: set(s["depends_on"]) for s in stages}
    by_id = {}
    for node in nodes:
        key = node["id"]
        if not re.fullmatch("[a-z][a-z0-9_]*", key) or key in by_id:
            raise ValueError(f"Invalid or duplicate node: {key}")
        if any(not node[field].strip() for field in ("title", "output", "check")):
            raise ValueError(f"Missing work description: {key}")
        by_id[key] = node["stage"]
    if set(by_id.values()) != set(gates) or len(gates) != len(stages):
        raise ValueError("The plan must cover exactly the research stages")

    projected = {stage: set() for stage in gates}
    for node in nodes:
        needs = node["needs"]
        if len(set(needs)) != len(needs) or set(needs) - by_id.keys():
            raise ValueError(f"Duplicate or unknown inputs: {node['id']}")
        for parent in needs:
            if by_id[parent] != node["stage"]:
                projected[node["stage"]].add(by_id[parent])
    if projected != gates:
        raise ValueError("Cross-stage edges disagree with graph.json")
    TopologicalSorter(gates).prepare()
    TopologicalSorter({n["id"]: n["needs"] for n in nodes}).prepare()


def render(nodes):
    lines = [
        "<!-- Generated from simulation-plan.json by simulation_plan.py --write -->",
        "# Simulation and inference plan",
        "",
        "Draft. Each arrow carries a work product. The [research gates](graph.json) also",
        "require independent review before the next stage. A node records a proposed",
        "task, not a result. The diagram shows the continuation path for surviving cases.",
        "A stop or missing input does not advance later stages.",
        "",
        "See the [methods and worked deduction](../docs/SIMULATION.md) and",
        "[dependency choices](../docs/DEPENDENCIES.md). Check [current status](../STATUS.md) for the next gate.",
        "",
        "```mermaid",
        "flowchart TD",
    ]
    for node in nodes:
        lines.append(f'  {node["id"]}["{node["stage"]} · {node["title"]}"]')
        lines.extend(f'  {parent} --> {node["id"]}' for parent in node["needs"])
    lines.extend([
        "```", "", "## Deliverables and stopping rules", "",
        "| Task | Required output | Review |", "| --- | --- | --- |",
    ])
    for n in nodes:
        lines.append(f"| {n['stage']} · {n['title']} | {n['output']} | {n['check']} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate SIMULATION_PLAN.md")
    args = parser.parse_args()
    plan = json.loads((ROOT / "simulation-plan.json").read_text(encoding="utf-8"))
    graph = json.loads((ROOT / "graph.json").read_text(encoding="utf-8"))
    validate(plan["nodes"], graph["stages"])
    page = render(plan["nodes"])
    if args.write:
        PAGE.write_text(page, encoding="utf-8", newline="\n")
    elif not PAGE.exists() or PAGE.read_text(encoding="utf-8") != page:
        raise SystemExit("Stale SIMULATION_PLAN.md. Run simulation_plan.py --write")
    print(f"Checked {len(plan['nodes'])} tasks across {len(graph['stages'])} research stages.")
