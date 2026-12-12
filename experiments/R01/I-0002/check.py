"""Frozen R01 pilot. Structural and exact ledger checks, without a physics model."""

import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCES = {
    "li_ion": ("S-0001", "extract"),
    "mechanical": ("S-0005", "abstract"),
    "mediated": ("S-0020", "extract"),
    "photo_thermal": ("S-0033", "abstract"),
}
PHASES = ("charge", "hold", "discharge", "reset")
PAIRS = ("AB", "MN", "RS", "GH")
TOKENS = set("".join(PAIRS))
INTERNAL = {"config", "mediator"}
NODES = INTERNAL | {"terminal", "heat", "light", "mechanical"}
FIELDS = ("status", "attribution", "observation")
COVERAGE = (
    "ambiguous_closed_pair", "heat_only", "external_input", "missing_flows",
    "missing_counter_reset", "missing_gate_reset", "impossible_reactants",
    "energy_overdraft", "broken_pair_balance", "valid_split", "known_zero_flow",
)


def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError(f"non-JSON constant {token}")


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig") as handle:
        return json.load(handle, object_pairs_hook=unique_object, parse_constant=reject_constant)


def canonical(value):
    # JSON serialization distinguishes true, 1 and 1.0, unlike Python equality.
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))


def named(value):
    return isinstance(value, str) and bool(value.strip())


def check_atlas(data):
    errors = []
    if not isinstance(data, dict) or data.get("schema") != "amperes-atlas/1":
        return ["invalid schema"]
    examples = data.get("examples")
    if not isinstance(examples, list):
        return ["examples must be a list"]
    families, identifiers = set(), set()
    for i, example in enumerate(examples):
        where = f"examples[{i}]"
        if not isinstance(example, dict):
            errors.append(f"{where}: expected object")
            continue
        key = example.get("id")
        if not named(key) or key in identifiers:
            errors.append(f"{where}: invalid or duplicate id")
        else:
            identifiers.add(key)
        family = example.get("family")
        if not named(family) or family not in SOURCES:
            errors.append(f"{where}: unknown family")
        else:
            families.add(family)
            source, level = SOURCES[family]
            reading = example.get("reading_level")
            if (example.get("source_id") != source or not named(reading)
                    or not re.match(rf"^{level}\b", reading.strip(), re.IGNORECASE)):
                errors.append(f"{where}: check pinned source and reading level")
        for field in ("conditions", "units"):
            if not example.get(field):
                errors.append(f"{where}: missing or empty {field}")
        state_ids = set()
        for field in ("states", "transitions", "ports", "reservoirs", "unknowns"):
            rows = example.get(field)
            if not isinstance(rows, list) or not rows:
                errors.append(f"{where}: missing or empty {field} list")
                continue
            for j, row in enumerate(rows):
                loc = f"{where}.{field}[{j}]"
                if not row:
                    errors.append(f"{loc}: empty entry")
                elif field != "unknowns" and not isinstance(row, dict):
                    errors.append(f"{loc}: expected object")
                elif field == "states":
                    state = row.get("id")
                    if not named(state) or state in state_ids:
                        errors.append(f"{loc}: invalid or duplicate state id")
                    else:
                        state_ids.add(state)
                elif field == "transitions":
                    for end in ("from", "to"):
                        state = row.get(end)
                        if not named(state) or state not in state_ids:
                            errors.append(f"{loc}: undeclared {end} state")
    for family in sorted(SOURCES.keys() - families):
        errors.append(f"missing family {family}")
    return errors


def counts(values):
    return (isinstance(values, dict) and values.keys() <= TOKENS
            and all(type(n) is int and n >= 0 for n in values.values()))


def transfer(flow):
    if not isinstance(flow, list) or len(flow) != 3:
        return False
    source, sink, joules = flow
    return (named(source) and named(sink) and source in NODES and sink in NODES
            and source != sink and (source in INTERNAL or sink in INTERNAL)
            and type(joules) is int and joules > 0)


def malformed(case):
    if not isinstance(case, dict) or not named(case.get("id")):
        return "missing or invalid case identifier"
    initial = case.get("initial")
    if not counts(initial) or initial.keys() != TOKENS:
        return "initial inventory"
    steps = case.get("steps")
    if not isinstance(steps, list) or len(steps) != len(PHASES):
        return "number of phases"
    for phase, step in zip(PHASES, steps):
        if not isinstance(step, dict) or step.get("phase") != phase:
            return f"expected phase {phase}"
        if not counts(step.get("consume")) or not counts(step.get("produce")):
            return f"{phase}: token counts"
        if "flows" not in step:
            return f"{phase}: absent flows key"
        flows = step["flows"]
        if flows is not None and (not isinstance(flows, list) or not all(map(transfer, flows))):
            return f"{phase}: malformed transfer list"
    return None


def evaluate(case):
    """Return a projection, diagnostics and the controls witnessed by this case."""
    tags = []

    def result(status, reason, sources="unknown", projection=None):
        actual = {"status": status, "attribution": sources, "observation": projection}
        return actual, reason, tags

    problem = malformed(case)
    if problem:
        return result("invalid", problem)

    initial = case["initial"]
    tokens = initial.copy()
    stock = {"config": 0, "mediator": 0}
    observation, missing = [], []
    sources, exports = set(), set()
    external = False
    for step in case["steps"]:
        phase = step["phase"]
        # Production is unavailable at the consumption boundary of this step.
        for key, amount in step["consume"].items():
            if amount > tokens[key]:
                tags.append("impossible_reactants")
                return result("invalid", f"{phase}: insufficient {key}")
            tokens[key] -= amount
        for key, amount in step["produce"].items():
            tokens[key] += amount
        for left, right in PAIRS:
            if tokens[left] + tokens[right] != initial[left] + initial[right]:
                tags.append("broken_pair_balance")
                return result("invalid", f"{phase}: unbalanced {left}{right}")

        if step["flows"] is None:
            missing.append(phase)
        if missing:
            # Stocks after the first missing phase cannot be inferred.
            continue
        terminal_in = terminal_out = heat_out = 0
        for j, (source, sink, joules) in enumerate(step["flows"]):
            if source in INTERNAL:
                if stock[source] < joules:
                    tags.append("energy_overdraft")
                    return result("invalid", f"{phase}: flow {j} overdraws {source}")
                stock[source] -= joules
            elif source == "terminal":
                terminal_in += joules
            else:
                external = True
            if sink in INTERNAL:
                stock[sink] += joules
            else:
                exports.add(sink)
                if sink == "terminal":
                    terminal_out += joules
                    if phase == "discharge":
                        sources.add(source)
                elif sink == "heat":
                    heat_out += joules
        observation.append([phase, tokens["B"], terminal_in, terminal_out, heat_out])

    if missing:
        tags.append("missing_flows")
        return result("unknown", "missing flows: " + ", ".join(missing))
    unrestored = [k for k in sorted(TOKENS) if tokens[k] != initial[k]]
    unrestored.extend(k for k in sorted(stock) if stock[k] != 0)
    if unrestored:
        if tokens["R"] != initial["R"]:
            tags.append("missing_counter_reset")
        if tokens["G"] != initial["G"]:
            tags.append("missing_gate_reset")
        return result("open", "not restored: " + ", ".join(unrestored))

    if external:
        tags.append("external_input")
    if exports == {"heat"}:
        tags.append("heat_only")
    if sources == INTERNAL:
        tags.append("valid_split")
    if all(step["flows"] == [] for step in case["steps"]):
        tags.append("known_zero_flow")
    status = "external" if external else "closed"
    return result(status, "restored", "+".join(sorted(sources)) or "none", observation)


def compare(fixtures, expected):
    errors = []
    if not isinstance(fixtures, list):
        errors.append("fixtures must be a list")
        fixtures = []
    if not isinstance(expected, dict):
        errors.append("expected labels must be keyed by case id")
        expected = {}

    cases = []
    seen = set()
    coverage = {key: [] for key in COVERAGE}
    pool = defaultdict(set)
    for index, fixture in enumerate(fixtures):
        key = fixture.get("id") if isinstance(fixture, dict) else None
        actual, reason, tags = evaluate(fixture)
        if not named(key):
            errors.append(f"fixture {index}: missing or invalid id")
            target = None
        else:
            if key in seen:
                errors.append(f"fixture {index}: duplicate id {key}")
            seen.add(key)
            target = expected.get(key)
        for tag in tags:
            coverage[tag].append(key)
        if actual["status"] == "closed":
            pool[canonical(actual["observation"])].add(actual["attribution"])
        mismatch = [
            field for field in FIELDS
            if not isinstance(target, dict) or field not in target
            or canonical(actual[field]) != canonical(target[field])
        ]
        cases.append({
            "id": key, "expected": target, "actual": actual, "reason": reason,
            "mismatch": mismatch, "observation_only": None,
        })

    if len(seen) < 12:
        errors.append("fewer than twelve distinct fixture ids")
    for key in sorted(expected.keys() - seen):
        errors.append(f"expected id absent from fixtures: {key}")
    for key in sorted(seen - expected.keys()):
        errors.append(f"missing expected id: {key}")

    # This lookup exposes ambiguity within the finite sample. It does not
    # estimate out-of-sample predictive performance. External cases stay out.
    for case in cases:
        actual = case["actual"]
        if actual["status"] != "closed":
            continue
        labels = sorted(pool[canonical(actual["observation"])])
        case["observation_only"] = labels[0] if len(labels) == 1 else "unknown"
        if len(labels) > 1:
            coverage["ambiguous_closed_pair"].append(case["id"])
            case["pooled_attributions"] = labels

    for tag, witnesses in coverage.items():
        if not witnesses:
            errors.append(f"missing control: {tag}")
    matched = sum(not case["mismatch"] for case in cases)
    if matched != len(cases):
        errors.append("expected and actual results differ")
    return {
        "cases": cases, "fixture_count": len(cases), "matched": matched,
        "distinct_ids": len(seen), "coverage": coverage, "errors": errors,
    }


def main():
    inputs, failures = {}, []
    for name in ("atlas.json", "fixtures.json", "expected.json"):
        try:
            inputs[name] = read(name)
        except (OSError, ValueError) as error:
            failures.append(f"{name}: {error}")
            inputs[name] = None

    atlas_errors = check_atlas(inputs["atlas.json"])
    report = compare(inputs["fixtures.json"], inputs["expected.json"])
    report["input_errors"] = failures
    report["atlas_errors"] = atlas_errors
    report["requires_review"] = [
        "source locators, scope, declared units and scale",
        "counter-reaction, signed port direction and storage or reset gaps",
        "null values and reasons, limitations and independent review",
    ]
    report["checks_passed"] = not (failures or atlas_errors or report["errors"])
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))
    return 0 if report["checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
