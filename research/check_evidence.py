"""Check the archived R00–R03 evidence from Git and disk without rerunning solvers."""

import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def archived_protocol(stage, iteration, name, revision):
    path = ROOT / "experiments" / stage / iteration / name
    rel = path.relative_to(ROOT).as_posix()
    original = subprocess.check_output(["git", "show", f"{revision}:{rel}"], cwd=ROOT)
    text = path.read_text(encoding="utf-8")
    require(original.decode("utf-8") == text, f"Changed protocol: {rel}")
    return text


def check_screening():
    archived_protocol("R00", "I-0001", "FROZEN.md", "744dd02")
    first = archived_protocol("R03", "I-0004", "PROTOCOL.md", "52e2a5a")
    followup = archived_protocol("R03", "I-0005", "PROTOCOL.md", "9471296")
    root = ROOT / "experiments" / "R03"
    searches = {}
    for line in first.splitlines():
        if line.startswith("| REF-"):
            ref, one, two, _ = line.strip("| ").split(" | ")
            searches[root / "I-0004" / ref] = [one, two]
    for lane in ("primary", "repeat"):
        searches[root / "I-0005" / lane] = [
            line[2:] for line in followup.splitlines() if line.startswith("- ")
        ]
    require(len(searches) == 5, "Missing R03 screening lane")
    for folder, queries in searches.items():
        with (folder / "hits.csv").open(encoding="utf-8-sig", newline="") as src:
            rows = list(csv.DictReader(src))
        require(len(queries) == 2, f"Check query count for {folder}")
        expected = [(query, str(rank)) for query in queries for rank in range(1, 6)]
        require([(row["query"], row["rank"]) for row in rows] == expected,
                f"Ranks or query differ from archived screen in {folder}")
        notes = (folder / "sources.md").read_text(encoding="utf-8")
        for row in rows:
            require(row["url"].startswith("https://") and row["disposition"].strip()
                    and row["source_id"] and row["source_id"] in notes
                    and row["utc"].startswith("2026-12-12"), f"Incomplete hit in {folder}")
    print("R03 screening logs verified against the two frozen protocols")


def original_bytes(path, revision, expected, windows_text=False):
    rel = path.resolve().relative_to(ROOT).as_posix()
    raw = subprocess.check_output(["git", "show", f"{revision}:{rel}"], cwd=ROOT)
    disk = path.read_bytes()
    if windows_text:
        # Only the four shared R03 inputs were read through a CRLF checkout.
        # Git stores those text blobs as LF. Keep the actual captured hash.
        require(b"\r" not in raw, f"Unexpected line endings: {rel}")
        captured = raw.replace(b"\n", b"\r\n")
        require(disk in (raw, captured), f"Working file changed: {rel}")
    else:
        captured = raw
        require(disk == raw, f"Working file changed: {rel}")
    require(digest(captured) == expected, f"Input digest mismatch: {rel}")
    return captured


def check_run(stage, protocol_revision, sealed_revision, files):
    folder = ROOT / "experiments" / stage / f"I-{int(stage[1:]) + 1:04d}"
    manifest = read(folder / "runs/manifest.json")
    rev = manifest["revision"]
    require(rev.startswith(sealed_revision), f"Unexpected sealed revision for {stage}")
    seal_digest = manifest["seal_sha256" if stage == "R02" else "input_manifest_sha256"]
    inputs = json.loads(original_bytes(folder / "inputs.json", rev, seal_digest))
    require(inputs, f"Missing seal for {stage}")
    original_bytes(folder / "PROTOCOL.md", protocol_revision, inputs["PROTOCOL.md"])
    for filename, expected in inputs.items():
        shared = stage == "R03" and filename.startswith("../../../")
        original_bytes(folder / filename, rev, expected, shared)

    runs = manifest["runs"]
    if isinstance(runs, list):
        require(len(runs) == 2, f"Unexpected repeat count in {stage}")
        runs = {run["run"]: {files[0]: run} for run in runs}
    require(set(runs) == {"first", "repeat"}, f"Missing run in {stage}")
    for label, records in runs.items():
        require(set(records) == set(files), f"Missing stream set in {stage}")
        for method, record in records.items():
            require(record["exit"] == 0, f"Failure in {stage} {label} {method}")
            prefix = f"{label}/{method}" if stage == "R02" else label
            for suffix in ("stdout", "stderr"):
                stream = folder / "runs" / f"{prefix}.{suffix}"
                require(digest(stream.read_bytes()) == record[suffix] == runs["first"][method][suffix],
                        f"Digest or repeat mismatch: {stream}")
    print(stage, len(inputs), "sealed inputs and", len(files) * 2, "paired stdout/stderr sets verified")


if __name__ == "__main__":
    check_screening()
    for script in ("research/simulation_plan.py", "experiments/R00/I-0001/assemble.py"):
        subprocess.run([sys.executable, "-B", script], cwd=ROOT, check=True)
    check_run("R01", "1019bcf", "486f193", ["check"])
    check_run("R02", "4d7353d", "4979bd9", ["analytic", "numeric", "controls"])
    check_run("R03", "52e2a5a", "b92d9c8", ["arithmetic"])
    subprocess.run([sys.executable, "-B", "experiments/R02/I-0003/compare.py"], cwd=ROOT, check=True)
    ledger = read(ROOT / "experiments/R01/I-0002/runs/first.stdout")
    require(ledger["checks_passed"] and ledger["matched"] == ledger["fixture_count"] == 18,
            "Check R01 raw report")
    ambiguous = [c for c in ledger["cases"] if c["id"] in {"F01", "F02"}]
    require(len(ambiguous) == 2 and all(c["observation_only"] == "unknown" for c in ambiguous)
            and ambiguous[0]["actual"]["observation"] == ambiguous[1]["actual"]["observation"]
            and {c["actual"]["attribution"] for c in ambiguous} == {"config", "mediator"},
            "Missing R01 counterexample")
    arithmetic = read(ROOT / "experiments/R03/I-0004/runs/first.stdout")
    require(arithmetic["passed"] and arithmetic["checks"]["unmeasured"], "Check R03 arithmetic")
    print("Archive checks passed. Scientific review and reference eligibility remain separate.")
