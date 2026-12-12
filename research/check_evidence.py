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


def sealed_screen(iteration, frozen, archived, query_count):
    root = ROOT / "experiments/R03" / iteration
    protocol = archived_protocol("R03", iteration, "PROTOCOL.md", frozen)
    queries = re.findall(r"^- `([^`]+)`$", protocol, re.MULTILINE)
    require(len(queries) == len(set(queries)) == query_count, f"{iteration} frozen queries")
    result = archived_file(root / "RESULT.md", archived, text=True).decode("utf-8")
    lanes = {}
    for lane in ("primary", "repeat"):
        folder = root / lane
        seal = re.search(rf"^\| \[\w+\]\({lane}/sources\.md\) \| ([0-9a-f]{{64}}) "
                         r"\| ([0-9a-f]{64}) \|$", result, re.MULTILINE)
        require(seal, f"Missing {iteration} report digests for {lane}")
        for name, expected in zip(("hits.csv", "sources.md"), seal.groups()):
            raw = archived_file(folder / name, archived, text=True)
            require(digest(raw) == expected, f"{iteration} report hash: {lane}/{name}")
        notes = (folder / "sources.md").read_text(encoding="utf-8")
        with (folder / "hits.csv").open(encoding="utf-8-sig", newline="") as src:
            reader = csv.DictReader(src)
            require(reader.fieldnames == "query utc rank title url disposition source_id".split(),
                    f"{iteration} CSV fields: {lane}")
            rows = list(reader)
        for row in rows:
            require(row["title"].strip() and row["url"].startswith("https://")
                    and row["disposition"].strip() and row["source_id"]
                    and re.search(rf"\b{re.escape(row['source_id'])}\b", notes),
                    f"{iteration} source record: {lane} {row['rank']}")
        lanes[lane] = (notes, rows)
    return queries, lanes


def check_repository_screen():
    queries, lanes = sealed_screen("I-0006", "cb3b811", "09f08d8", 4)
    reports = {}
    for lane, (notes, rows) in lanes.items():
        # Empty queries have no CSV row. Check the two archived ledger formats
        # explicitly rather than treating an omitted search as exhaustion.
        ledger = re.findall(r"^\| (?:Q\d+ )?`([^`]+)` \| (\d\d:\d\d:\d\d) \| ([^|]+) \|$",
                            notes, re.MULTILINE)
        empty, full = (("0", "5") if lane == "primary" else
                       ("Exhausted at zero, explicit empty result", "1–5"))
        require([q for q, _, _ in ledger] == queries and
                [count for _, _, count in ledger] == [empty, empty, full, full],
                f"I-0006 query coverage or exhaustion: {lane}")
        expected_hits = [(q, f"2026-12-12T{utc}Z", str(rank))
                         for q, utc, count in ledger if count == full for rank in range(1, 6)]
        require([(row["query"], row["utc"], row["rank"]) for row in rows] == expected_hits,
                f"I-0006 ordered hits: {lane}")
        reports[lane] = [(row["url"], row["disposition"].split()[0]) for row in rows]
    require(reports["primary"] == reports["repeat"], "I-0006 ranked URL or outcome disagreement")
    print("I-0006 report hashes, explicit exhaustion and ordered 0/0/5/5 screens verified")


def check_nasa_screen():
    queries, lanes = sealed_screen("I-0009", "d9c5859", "39b1c38", 2)
    catalogue = "https://ntrs.nasa.gov/citations/20210024704"
    reports = {}
    for lane, (notes, rows) in lanes.items():
        ledger = re.findall(r"^\| (\d\d:\d\d:\d\d) \| `([^`]+)` \| ([^|]+) \|$",
                            notes, re.MULTILINE)
        counts = (["5", "0, exhausted"] if lane == "primary" else
                  ["First five URL hits opened, two distinct PDFs.",
                   "Exhausted at zero, explicit empty result."])
        require([(q, count) for _, q, count in ledger] == list(zip(queries, counts)),
                f"I-0009 query coverage or exhaustion: {lane}")
        expected = [(queries[0], f"2026-12-12T{ledger[0][0]}Z", str(rank))
                    for rank in range(1, 6)]
        require([(r["query"], r["utc"], r["rank"]) for r in rows] == expected,
                f"I-0009 ordered hits: {lane}")

        # Four page fragments share one PDF. Agreement on ranked attachments
        # does not mean that both reviewers accessed the catalogue listing.
        ids = ("S-0166", "S-0167") if lane == "primary" else ("Y1", "Y2")
        require([r["source_id"] for r in rows] == [ids[i] for i in (0, 1, 0, 0, 0)],
                f"I-0009 PDF grouping: {lane}")
        hashes = re.findall(r"`([0-9a-f]{64})`", notes)
        require(len(hashes) == len(set(hashes)) == 2 and "#06T05" in notes,
                f"I-0009 recorded PDF digests or run ID: {lane}")
        reports[lane] = ([(r["url"], r["disposition"].split()[0]) for r in rows], hashes)
        access = ("record lists one STI file" if lane == "primary" else
                  "Repository attachment listing unknown.")
        require(catalogue in notes and access in notes, f"I-0009 catalogue access: {lane}")
    require(reports["primary"] == reports["repeat"], "I-0009 ranked hits or PDF hashes differ")
    print("I-0009 report hashes, 5/0 screens and recorded PDF digests agree. "
          "Catalogue listing inspected by primary only.")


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


def discharge_archive(iteration, frozen, sealed, archived, failed=False):
    root = ROOT / "experiments/R03" / iteration
    hashes = json.loads(archived_file(root / "sealed.json", sealed))
    require(set(hashes) == {"PROTOCOL.md", "capture.py", "primary.py", "repeat.py"},
            f"{iteration} seal incomplete")
    # All four inputs were sealed as LF, including the I-0013 protocol.
    original_bytes(root / "PROTOCOL.md", frozen, hashes["PROTOCOL.md"])
    inputs = {name: original_bytes(root / name, sealed, sha) for name, sha in hashes.items()}
    runs = root / "runs"
    manifest = json.loads(archived_file(runs / "manifest.json", archived, text=True))
    require(manifest["passed"] is (not failed) and manifest["python"]
            and set(manifest["runs"]) == {"primary", "repeat"}, f"{iteration} manifest")
    if not failed:
        require(manifest["checks"] and all(row and all(v is True for v in row.values())
                                           for row in manifest["checks"].values()),
                f"{iteration} manifest checks")
    reports = {}
    for lane, record in manifest["runs"].items():
        failure = failed and lane == "repeat"
        status = "exit" if iteration == "I-0013" else "status"
        require(record == {"args": ["-B", f"{lane}.py"], status: int(failure)},
                f"{iteration} process record: {lane}")
        stdout = archived_file(runs / f"{lane}.stdout", archived)
        stderr = archived_file(runs / f"{lane}.stderr", archived)
        if failure:
            require(not stdout and stderr.rstrip().endswith(
                b"TypeError: solve() missing 1 required positional argument: 'aux'"),
                "I-0010 missing original failure")
        else:
            require(not stderr, f"{iteration} unexpected stderr: {lane}")
            reports[lane] = json.loads(stdout)
    return inputs, reports


def check_discharge_retry():
    old, failed = discharge_archive("I-0010", "3e3a601", "7b709af", "57b45dc", failed=True)
    new, runs = discharge_archive("I-0011", "57b45dc", "425d0f3", "1380c10")
    require(old["capture.py"] == new["capture.py"] and old["primary.py"] == new["primary.py"]
            and failed["primary"] == runs["primary"]
            and old["repeat.py"].replace(b'"infeasible": (2.5, 0, 1, 1, 0)',
                                         b'"infeasible": (2.5, 0, 1, 1, 1, 0)', 1) == new["repeat.py"],
            "I-0011 retry changed more than the infeasible fixture")
    events = {"ideal": "empty", "resistive": "empty", "voltage": "voltage cutoff",
              "fold": "fold", "onset": "voltage cutoff", "infeasible": "infeasible",
              "device": "empty", "invalid": "invalid"}
    energies = "cell_J out_J source_J heat_J aux_J conversion_J".split()
    limits = {"duration_s": 0.1, "z_end": 1e-5, "charge_C": 0.01, **dict.fromkeys(energies, 0.5)}
    for lane, cases in runs.items():
        require({name: row["event"] for name, row in cases.items()} == events,
                f"I-0011 case coverage and events: {lane}")
    for name in events:
        a, b = runs["primary"][name], runs["repeat"][name]
        require(a["passed"] and [r["max_step_s"] for r in a["refinements"]] == [4, 1, 0.25],
                f"I-0011 primary refinements: {name}")
        if name == "invalid":
            require(all(r[k] is None for r in (a, b) for k in limits), "I-0011 invalid credited")
            continue
        require(all(abs(a[k] - b[k]) <= tol for k, tol in limits.items()),
                f"I-0011 paired metrics: {name}")
        initial = name in ("infeasible", "onset")
        if not initial:
            require(b["coarse"]["intervals"] < b["intervals"], f"I-0011 repeat refinement: {name}")
        for r in (a, b):
            t = r["duration_s"]
            require((t == r["out_J"] == 0 if initial else t > 0)
                    and abs(r["charge_C"] - 10800 * (1 - r["z_end"])) <= 0.01
                    and abs(r["source_J"] - r["cell_J"] - r["heat_J"]) <= 0.5
                    and abs(r["cell_J"] - r["out_J"] - r["aux_J"] - r["conversion_J"]) <= 0.5
                    and abs(r["out_J"] - 2.16 * t) <= 0.5
                    and abs(r["aux_J"] - (0.12 * t if name == "device" else 0)) <= 0.5
                    and abs(r["conversion_J"] - (0.24 * t if name == "device" else 0)) <= 0.5,
                    f"I-0011 charge or work accounting: {name}")
    print("I-0010 archived TypeError verified. I-0011 fixture correction and eight case pairs verified.")


def check_m1b_screen():
    root = ROOT / "experiments/R03/I-0012"
    protocol = archived_protocol("R03", "I-0012", "PROTOCOL.md", "17a8fcd")
    anchors = re.findall(r"^- `(https://[^`]+)`$", protocol, re.MULTILINE)
    result = archived_file(root / "RESULT.md", "2b3a0e3", text=True).decode("utf-8")
    seals = re.findall(r"^\| \[[^]]+\]\(([^)]+)\) \| ([0-9a-f]{64}) \|$", result, re.MULTILINE)
    require([name for name, _ in seals] == ["primary/hits.csv", "primary/sources.md",
                                             "repeat/sources.md"], "I-0012 report set")
    for name, sha in seals:
        require(digest(archived_file(root / name, "2b3a0e3", text=True)) == sha,
                f"I-0012 report hash: {name}")
    with (root / "primary/hits.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    urls = [row["url"] for row in rows]
    require(len(urls) == 9 and urls[:2] == anchors and urls[2] == anchors[1]
            and urls[5:7] == urls[7:] and len(set(urls)) == 6, "I-0012 primary access log")
    repeat = (root / "repeat/sources.md").read_text(encoding="utf-8")
    require("exceeded the one-retry limit" in result and "All extra attempts failed" in result
            and "Direct HTTPS twice" in repeat and "HTTPS 403 twice" in repeat,
            "I-0012 repeat access deviation missing")
    print("I-0012 report hashes verified. Repeat exceeded retry limit. Extra attempts failed.")


def check_current_transfer():
    _, runs = discharge_archive("I-0013", "1a8ae4b", "48b42fc", "d8e92ba")
    a, b = runs["primary"], runs["repeat"]
    grid = a["current_grid"]
    require(len(grid) == b["grid"]["count"] == 101 and b["grid"]["max_error_V"] <= 1e-12
            and b["grid"]["max_error_s"] <= 1e-8, "I-0013 grid coverage")
    for i, row in enumerate(grid):
        z = i / 100
        require(row["z"] == z and abs(row["duration_s"] - 18000 * (1 - z)) <= 1e-8
                and all(abs(row["voltage_V"][r] - (3 + 0.9 * z)) <= 1e-12 for r in ("A", "B")),
                f"I-0013 current grid: {i}")
    for report in runs.values():
        routes = report["routes"]
        require(report["passed"] and not report["failures"] and set(routes) == {"A", "B"}
                and all(routes["A"][k] > routes["B"][k] for k in ("duration_s", "out_J")),
                "I-0013 route ordering")
    for route, end, u, resistance in (("A", 1 / 75, 3.51, 0.1), ("B", 2 / 75, 3.57, 0.2)):
        x, y = a["routes"][route], b["routes"][route]
        require(all(row["event"] == "voltage cutoff" and abs(row["z_end"] - end) <= 1e-5
                    and row["duration_s"] > 0 and abs(row["out_J"] - 2.16 * row["duration_s"]) <= 0.5
                    for row in (x, y)) and abs(x["duration_s"] - y["duration_s"]) <= 0.1
                and abs(x["out_J"] - y["out_J"]) <= 0.5 and x["bracket_z"][0] <= end <= x["bracket_z"][1]
                and [r["intervals"] for r in x["refinements"]] == [64, 128, 256],
                f"I-0013 power comparison: {route}")
        p, q = a["recovery"][route], b["identification"][route]
        require(all(abs(fit["U_V"] - u) <= 1e-10 and abs(fit["R_ohm"] - resistance) <= 1e-10
                    for fit in (p["matched"], q["recovered"]))
                and all(p[k]["status"] == "abstain" and q[k] is None for k in ("repeated", "unmatched")),
                f"I-0013 recovery or abstention: {route}")
    require(abs(a["gap_V"] - 0.06) <= 1e-12
            and abs(b["second_V"]["A"] - b["second_V"]["B"] - 0.06) <= 1e-12,
            "I-0013 second-current voltage gap")
    for row, radius, admitted, overlap in zip(a["admissibility"], (0.01, 0.04),
                                               ([], ["A", "B"]), (None, [3.35, 3.37]), strict=True):
        other = b["bands"][str(radius)]
        require(row["radius_V"] == radius and row["candidates"] == other["midpoint_admits"] == admitted
                and row["overlap_V"] == other["overlap_V"] == overlap
                and row["status"] == "abstain" and other["selected"] is None,
                f"I-0013 midpoint evidence: {radius}")
    print("I-0013 sealed streams, current grid, power comparison, recovery and abstentions verified")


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
    check_nasa_screen()
    check_two_load()
    check_discharge_retry()
    check_m1b_screen()
    check_current_transfer()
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
