"""Check the archived R00–R03 evidence from Git and disk without rerunning solvers."""

import csv
from hashlib import sha256
import json
from pathlib import Path
import re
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


def archived_file(path, revision, text=False):
    rel = path.relative_to(ROOT).as_posix()
    original = subprocess.check_output(["git", "show", f"{revision}:{rel}"], cwd=ROOT)
    disk = path.read_bytes()
    require(disk == original or (text and disk == original.replace(b"\n", b"\r\n")),
            f"Changed archive file: {rel}")
    return original


def archived_protocol(stage, iteration, name, revision):
    path = ROOT / "experiments" / stage / iteration / name
    return archived_file(path, revision, text=True).decode("utf-8")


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


def check_repository_screen():
    root = ROOT / "experiments/R03/I-0006"
    protocol = archived_protocol("R03", "I-0006", "PROTOCOL.md", "cb3b811")
    queries = re.findall(r"^- `([^`]+)`$", protocol, re.MULTILINE)
    require(len(queries) == len(set(queries)) == 4, "I-0006 frozen queries")
    result = archived_file(root / "RESULT.md", "09f08d8", text=True).decode("utf-8")
    reports = {}
    for lane in ("primary", "repeat"):
        folder = root / lane
        seal = re.search(rf"^\| \[\w+\]\({lane}/sources\.md\) \| ([0-9a-f]{{64}}) "
                         r"\| ([0-9a-f]{64}) \|$", result, re.MULTILINE)
        require(seal, f"Missing I-0006 report digests for {lane}")
        for name, expected in zip(("hits.csv", "sources.md"), seal.groups()):
            raw = archived_file(folder / name, "09f08d8", text=True)
            require(digest(raw) == expected, f"I-0006 report hash: {lane}/{name}")

        # Empty queries have no CSV row. Check the two archived ledger formats
        # explicitly rather than treating an omitted search as exhaustion.
        notes = (folder / "sources.md").read_text(encoding="utf-8")
        ledger = re.findall(r"^\| (?:Q\d+ )?`([^`]+)` \| (\d\d:\d\d:\d\d) \| ([^|]+) \|$",
                            notes, re.MULTILINE)
        empty, full = (("0", "5") if lane == "primary" else
                       ("Exhausted at zero, explicit empty result", "1–5"))
        require([q for q, _, _ in ledger] == queries and
                [count for _, _, count in ledger] == [empty, empty, full, full],
                f"I-0006 query coverage or exhaustion: {lane}")
        expected_hits = [(q, f"2026-12-12T{utc}Z", str(rank))
                         for q, utc, count in ledger if count == full for rank in range(1, 6)]
        with (folder / "hits.csv").open(encoding="utf-8-sig", newline="") as src:
            reader = csv.DictReader(src)
            require(reader.fieldnames == "query utc rank title url disposition source_id".split(),
                    f"I-0006 CSV fields: {lane}")
            rows = list(reader)
        require([(row["query"], row["utc"], row["rank"]) for row in rows] == expected_hits,
                f"I-0006 ordered hits: {lane}")
        for row in rows:
            require(row["title"].strip() and row["url"].startswith("https://")
                    and re.search(rf"\b{re.escape(row['source_id'])}\b", notes),
                    f"I-0006 source record: {lane} {row['rank']}")
        reports[lane] = [(row["url"], row["disposition"].split()[0]) for row in rows]
    require(reports["primary"] == reports["repeat"], "I-0006 ranked URL or outcome disagreement")
    print("I-0006 report hashes, explicit exhaustion and ordered 0/0/5/5 screens verified")


def original_bytes(path, revision, expected, windows_text=False):
    rel = path.resolve().relative_to(ROOT).as_posix()
    raw = subprocess.check_output(["git", "show", f"{revision}:{rel}"], cwd=ROOT)
    disk = path.read_bytes()
    if windows_text:
        # Shared R03 inputs and the I-0008 protocol were captured as CRLF.
        # Git stores those text blobs as LF. Keep the actual captured hash.
        require(b"\r" not in raw, f"Unexpected line endings: {rel}")
        captured = raw.replace(b"\n", b"\r\n")
        require(disk in (raw, captured), f"Working file changed: {rel}")
    else:
        captured = raw
        require(disk == raw, f"Working file changed: {rel}")
    require(digest(captured) == expected, f"Input digest mismatch: {rel}")
    return captured


def check_two_load():
    root = ROOT / "experiments/R02/I-0008"
    seal = json.loads(archived_file(root / "sealed.json", "27b5265"))
    require(set(seal) == {"PROTOCOL.md", "primary.py", "repeat.py", "capture.py"},
            "I-0008 sealed files")
    original_bytes(root / "PROTOCOL.md", "e8efe0a", seal["PROTOCOL.md"], windows_text=True)
    for name, expected in seal.items():
        original_bytes(root / name, "27b5265", expected, windows_text=name == "PROTOCOL.md")

    runs = root / "runs"
    manifest = json.loads(archived_file(runs / "manifest.json", "c12e074", text=True))
    require(manifest["passed"] is True and set(manifest["executions"]) == {"primary", "repeat"},
            "I-0008 execution manifest")
    expected_keys = {(route, h, p) for route in ("passive", "A", "B", "N")
                     for h, p in ((0, 2.16), (0, 1.08), (900, 2.16), (900, 1.08), (0, 17.28))}
    tables = {}
    for lane, execution in manifest["executions"].items():
        require(execution == {"args": ["-B", f"{lane}.py"], "status": 0}
                and archived_file(runs / f"{lane}.stderr", "c12e074") == b"",
                f"I-0008 process failure: {lane}")
        report = json.loads(archived_file(runs / f"{lane}.stdout", "c12e074"))
        rows = report["cases"]
        table = {(r["route"], r["h_s"], r["P_W"]): r for r in rows}
        require(report["passed"] is True and not report["failures"]
                and len(rows) == 20 and table.keys() == expected_keys,
                f"I-0008 missing, duplicate or failed case: {lane}")
        for key, row in table.items():
            censored = row["P_W"] == 17.28
            require(row["censored"] is censored and
                    (row["duration_s"] == row["delivered_J"] == 0 if censored
                     else row["duration_s"] > 0 and row["delivered_J"] > 0),
                    f"I-0008 start condition: {lane} {key}")
            closure = row["closure_J" if lane == "primary" else "closure_error_J"]
            require(abs(closure) <= 1e-6 and (lane != "repeat" or 0 <= row["width_s"] <= 1e-7),
                    f"I-0008 closure or bracket: {lane} {key}")
        tables[lane] = table
    for field in ("duration_s", "delivered_J", "residual_J"):
        error = max(abs(tables["primary"][key][field] - tables["repeat"][key][field])
                    for key in expected_keys)
        require(error == manifest[f"max_error_{field}"] and error <= 1e-6,
                f"I-0008 paired comparison: {field}")
    print("I-0008 sealed inputs, paired streams, 16 interior cases and 4 no-start controls verified")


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
    check_repository_screen()
    check_two_load()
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
