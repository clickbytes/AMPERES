"""Check the archived R00–R03 evidence from Git and disk without rerunning solvers."""

import csv
from fractions import Fraction
from hashlib import sha256
from itertools import product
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


def sealed_archive(root, frozen, sealed, archived, programs):
    archived_file(root / "RESULT.md", archived, text=True)
    hashes = json.loads(archived_file(root / "sealed.json", sealed))
    require(set(hashes) == {"PROTOCOL.md", "capture.py", *programs}, f"{root.name} seal incomplete")
    original_bytes(root / "PROTOCOL.md", frozen, hashes["PROTOCOL.md"])
    inputs = {name: original_bytes(root / name, sealed, sha) for name, sha in hashes.items()}
    manifest = json.loads(archived_file(root / "runs/manifest.json", archived, text=True))
    return inputs, manifest


def discharge_archive(iteration, frozen, sealed, archived, *, stage="R03", failed_lane=None):
    root = ROOT / "experiments" / stage / iteration
    inputs, manifest = sealed_archive(root, frozen, sealed, archived, ("primary.py", "repeat.py"))
    runs = root / "runs"
    success = "computational_agreement" if iteration == "I-0017" else "passed"
    require(manifest[success] is (failed_lane is None) and manifest["python"]
            and set(manifest["runs"]) == {"primary", "repeat"}, f"{iteration} manifest")
    if iteration in ("I-0011", "I-0013"):
        require(manifest["checks"] and all(row and all(v is True for v in row.values())
                                           for row in manifest["checks"].values()),
                f"{iteration} manifest checks")
    reports = {}
    for lane, record in manifest["runs"].items():
        failure = lane == failed_lane
        status = "status" if iteration in ("I-0010", "I-0011") else "exit"
        require(record == {"args": ["-B", f"{lane}.py"], status: int(failure)},
                f"{iteration} process record: {lane}")
        stdout = archived_file(runs / f"{lane}.stdout", archived)
        stderr = archived_file(runs / f"{lane}.stderr", archived)
        if failure and iteration == "I-0010":
            require(not stdout and stderr.rstrip().endswith(
                b"TypeError: solve() missing 1 required positional argument: 'aux'"),
                "I-0010 missing original failure")
        else:
            require(not stderr, f"{iteration} unexpected stderr: {lane}")
            reports[lane] = json.loads(stdout)
    return inputs, reports


def check_discharge_retry():
    old, failed = discharge_archive("I-0010", "3e3a601", "7b709af", "57b45dc", failed_lane="repeat")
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


def lineage_screen(root, archived, *, repeat_log=False):
    result = archived_file(root / "RESULT.md", archived, text=True).decode("utf-8")
    seals = re.findall(r"^\| \[[^]]+\]\(([^)]+)\) \| ([0-9a-f]{64}) \|$", result, re.MULTILINE)
    expected = ["primary/hits.csv", "primary/sources.md"]
    if repeat_log:
        expected.append("repeat/hits.csv")
    require([name for name, _ in seals] == expected + ["repeat/sources.md"], f"{root.name} report set")
    for name, sha in seals:
        require(digest(archived_file(root / name, archived, text=True)) == sha,
                f"{root.name} report hash: {name}")
    with (root / "primary/hits.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    return result, [row["url"] for row in rows]


def check_m1b_screen():
    root = ROOT / "experiments/R03/I-0012"
    protocol = archived_protocol("R03", "I-0012", "PROTOCOL.md", "17a8fcd")
    anchors = re.findall(r"^- `(https://[^`]+)`$", protocol, re.MULTILINE)
    result, urls = lineage_screen(root, "2b3a0e3")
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


def indexed(rows, fields, expected):
    table = {tuple(row[k] for k in fields.split()): row for row in rows}
    require(len(rows) == len(table) and table.keys() == expected, f"Coverage mismatch: {fields}")
    return table


def check_observation_choice():
    _, lanes = discharge_archive("I-0014", "1aac6e8", "5082fd9", "526175f")
    scenarios = set(product(("1/200", "3/100", "2/25"), ("0", "1/40", "1/10"), ("1", "8")))
    actions = {(f"{z},{i}",) for z, i in product(("1/4", "1/2", "3/4"),
                                               ("3/5", "9/10", "6/5", "3/2", "9/5"))}
    actions.add(("abstain",))
    tables = []
    for data in lanes.values():
        require(data["passed"] and all(data["checks"].values()), "I-0014 unit controls")
        tables.append(indexed(data["scenarios"], "sigma epsilon lambda", scenarios))
    improved = skipped = 0
    for key, a in tables[0].items():
        b = tables[1][key]
        x, y = (indexed(row["actions"], "action", actions) for row in (a, b))
        require(all(x[k][v] == y[k][v] for k in x for v in ("feasible", "guarantee", "cost", "score"))
                and all(a[v] == b[v] for v in ("winner", "ties", "score", "fixed_score",
                                               "optional_score", "regret", "fixed_regret")),
                f"I-0014 method disagreement: {key}")
        scores = {k[0]: Fraction(v["score"]) for k, v in x.items() if v["feasible"]}
        best, fixed = max(scores.values()), scores["1/2,6/5"]
        require(a["ties"] == [a["winner"]] == [k for k, v in scores.items() if v == best]
                and Fraction(a["score"]) == best and Fraction(a["fixed_score"]) == fixed
                and Fraction(a["optional_score"]) == max(0, fixed)
                and Fraction(a["regret"]) == best - max(0, fixed)
                and Fraction(a["fixed_regret"]) == best - fixed, f"I-0014 baseline: {key}")
        improved += best > max(0, fixed)
        skipped += a["winner"] == "abstain"
    require((improved, skipped) == (4, 14), "I-0014 observation choices")
    print("I-0014 exact observation scores verified across 18 synthetic scenarios")


def check_passive_retry():
    old, failed = discharge_archive("I-0015", "8332e72", "a5a5a63", "eff1613",
                                    stage="R02", failed_lane="primary")
    new, runs = discharge_archive("I-0016", "eff1613", "580cd26", "6ca8f12", stage="R02")
    require(not failed["primary"]["passed"] and failed["primary"]["failures"] ==
            [[["M", 0, 8, 0, "onset"], "no-start probe"]] and failed["repeat"] == runs["repeat"]
            and failed["primary"]["cases"] == runs["primary"]["cases"]
            and all(old[k] == new[k] for k in ("repeat.py", "capture.py"))
            and old["primary.py"].replace(b"gap < 0 and t", b'(gap == 0 if row["scheme"] == "M" '
                                          b'else gap < 0) and t') == new["primary.py"],
            "I-0015 failure or I-0016 correction changed")
    keys = set(product("TUMABC", (0, 0.25), (1, 0.5), (0, 0.1), ("grid",)))
    keys.update((s, 0, 8, 0, "onset") for s in "TUMABC")
    keys.add(("T", 0, 1, 0, "equality"))
    a, b = (indexed(data["cases"], "scheme h_ratio p_ratio m probe", keys) for data in runs.values())
    for key, x in a.items():
        y = b[key]
        require(x["full"] == y["full"] and abs(x["duration_s"] - y["duration_s"]) <= 0.1
                and all(abs(sum(r[k] for k in ("out_J", "loss_J", "residual_J", "hold_loss_J",
                                                "debit_J")) - 15552) <= 0.5 for r in (x, y)),
                f"I-0016 service or ledger: {key}")
        if key[-1] == "onset":
            require(all(r["duration_s"] == r["out_J"] == r["loss_J"] == 0 and not r["full"]
                        for r in (x, y)), "I-0016 onset")
        elif key[-1] == "equality":
            require(x["full"] and x["duration_s"] == 3600, "I-0016 deadline equality")
        elif key[0] in "ABC":
            require(a[("M", *key[1:])]["out_J"] >= x["out_J"], "I-0016 relaxed upper bound")
    print("I-0015 onset failure retained. I-0016 corrected assertion and 55 pairs verified.")


def check_architecture():
    _, lanes = discharge_archive("I-0017", "92c3443", "c88b0a1", "33c502e", stage="R02")
    p, r = lanes["primary"], lanes["repeat"]
    require(p["computation_complete"] and r["arithmetic_ok"] and not r["passed"]
            and not p["predictions_passed"] and p["failed_predictions"] ==
            ["half_extended_excluded_by_gross_bound"]
            and not r["predictions"]["expanded_excluded_by_gross_bound_1/2"],
            "I-0017 failed gross prediction missing")
    keys = {(h, l, b) for h in (0.25, 0.5) for l, b in ((1, 1), (4, 4), (1, 4), (1, 2))}
    x, y = (indexed(t["cases"], "h_ratio l b", keys) for t in (p, r))
    for k in keys:
        for field, interval in (("upper", "upper"), ("full_margin", "margin")):
            low, high = (Fraction(y[k][interval + suffix]) for suffix in ("_lo", "_hi"))
            require(0 <= high - low <= Fraction(1, 10**8)
                    and float(low) - 1e-12 <= x[k][field] <= float(high) + 1e-12,
                    f"I-0017 rational enclosure: {k} {field}")
        require(x[k]["strict_exclusion"] == y[k]["excluded"] == (k[1] == k[2])
                and x[k]["witness"] == y[k]["witness"] == (k[0] == 0.25 and k[1] != k[2]),
                f"I-0017 exclusion or witness: {k}")

    _, lanes = discharge_archive("I-0019", "d429905", "4a9fac2", "8729904", stage="R02")
    keys = {(v,) for v in ("0", "0.25", "0.5", "0.75", "1", "equality", "insufficient")}
    x, y = (indexed(t["cases"], "case", keys) for t in lanes.values())
    require(all(t["passed"] and t["extended_margin"] < 0 for t in lanes.values())
            and lanes["repeat"]["survival_strict_upper"] == "5/8"
            and abs(lanes["primary"]["extended_margin"] - lanes["repeat"]["extended_margin"]) <= 1e-6,
            "I-0019 separate endpoint bound")
    for k, row in x.items():
        fine, coarse = y[k], y[k]["coarse"]
        require(row["full"] == fine["full"] == coarse["full"] ==
                (k[0] in ("0.25", "0.5", "0.75", "equality"))
                and coarse["steps"] < fine["steps"] and abs(row["closure"]) <= 1e-10
                and all(t["conservation"] <= 1e-10 and t["hypothetical"] != t["full"]
                        for t in (fine, coarse))
                and all(abs(t[v] - fine[v]) <= 1e-6 for t in (row, coarse)
                        for v in ("low_end", "high_end", "margin")), f"I-0019 sharing: {k}")
    print("I-0017 failed gross prediction preserved. I-0019 endpoint exclusion and sharing verified.")


def check_hydra():
    root = ROOT / "experiments/R03"
    protocol = archived_protocol("R03", "I-0018", "PROTOCOL.md", "79c89f6")
    result, urls = lineage_screen(root / "I-0018", "4a9fac2")
    anchor = "https://lemonergy.com/data/ageing/hydra-mj1-2024/"
    release = "https://zenodo.org/records/13318553"
    name = "INR18650_MJ1_12.parquet"
    file_url = f"{release}/files/{name}?download=1"
    require(anchor in protocol and urls == [anchor, release, anchor + "manifest.json", release,
            release + "/files/metadata.csv?download=1", file_url]
            and "one inspection" in result and "eligibility unconfirmed" in result,
            "I-0018 access scope or eligibility")
    notes = (root / "I-0018/primary/sources.md").read_text(encoding="utf-8")
    repeat = (root / "I-0018/repeat/sources.md").read_text(encoding="utf-8")
    require("One focused retry returned inaccessible" in repeat and
            all(v in notes and v in repeat for v in (name, "MJ1-028", "2818574758")),
            "I-0018 incomplete specimen lineage")

    folder = root / "I-0020"
    _, manifest = sealed_archive(folder, "8729904", "68a56c3", "07dc0ba",
                                 ("decode.py", "range_reader.py"))
    streams = {n: archived_file(folder / "runs" / n, "07dc0ba")
               for n in ("decode.stdout", "decode.stderr")}
    require(manifest["exit"] == 0 and manifest["args"] == ["-B", "decode.py"]
            and not streams["decode.stderr"] and manifest["streams"] ==
            {n: digest(data) for n, data in streams.items()}, "I-0020 decoder streams")
    report = json.loads(streams["decode.stdout"])
    require(report["status"] == "potential" and not report["failures"]
            and report["python"] == manifest["python"] and report["python"].startswith("3.14.7 ")
            and report["machine"] == "AMD64" and report["pyarrow"] == "23.0.1"
            and [report[k] for k in ("specimen", "device", "unit", "channel", "test", "steps")] ==
            ["MJ1-028", 240022, 6, 4, 2818574758, [29, 32]], "I-0020 context")
    # This capture used one suffix and one catalogue request. No full-file
    # digest or independent decoding of the remote bytes can be inferred.
    tail = report["suffix"]
    request, = report["audit"]
    require(report["url"] == file_url and report["length"] == 2953732921
            and request["ETag"] is None and request["Last-Modified"] is None
            and report["requests"] == request["attempt"] == 1 and request["status"] == 206
            and request["content_range"] == "bytes 2953470777-2953732920/2953732921"
            and request["start"] == tail["start"] == 2953470777
            and request["end"] == tail["end_inclusive"] == 2953732920
            and report["bytes_read"] == request["bytes"] == tail["bytes"] == 262144
            and request["sha256"] == request["range_sha256"] == tail["sha256"]
            and tail["sha256"] in notes, "I-0020 S-0191 suffix range or budget")
    meta = report["metadata"]
    api, = meta["audit"]
    require(meta["url"] == "https://zenodo.org/api/records/13318553"
            and api["attempt"] == 1 and api["status"] == 200 and 0 < api["bytes"] <= 1 << 20
            and meta["record_id"] == 13318553 and meta["version"] == "1.0.0"
            and meta["license_id"] == "cc-by-4.0" and len(meta["matches"]) == 1
            and meta["matches"][0]["key"] == name and meta["matches"][0]["size"] == report["length"],
            "I-0020 catalogue identity or budget")
    footer = report["footer"]
    fields = {"test_id", "step_id", "Time [datetime]", "Voltage [V]", "Current [A]",
              "Power [W]", "Temperature [degC]"}
    groups = footer["groups"]
    require(footer["group_count"] == len(groups) == 2 and footer["possible_groups"] == [0, 1]
            and len(footer["fields"]) == 17 and [g["rows"] for g in groups] == [67108864, 29923893]
            and not footer["missing_or_nonunique_projection"] and footer["footer_bytes"] == 11449
            and sum(g["rows"] for g in groups) == footer["rows"] == 97032757
            and sum(g["compressed_bytes"] for g in groups) == footer["possible_compressed_bytes"]
            == 913881560, "I-0020 footer coverage or projection total")
    for i, g in enumerate(groups):
        test, step = (g["statistics"][key] for key in ("test_id", "step_id"))
        chunks = g["projection"]
        require(g["index"] == i and not g["excluded_by"] and not g["uncertain_predicates"]
                and test["min_raw"] == test["max_raw"] == report["test"]
                and step["min_raw"] == 1 and step["max_raw"] == 32 and chunks.keys() == fields
                and sum(c["compressed_bytes"] for c in chunks.values()) == g["compressed_bytes"],
                f"I-0020 candidate group {i}")
    print("I-0018 partial lineage and I-0020 bounded footer logs verified. Two candidate groups only.")


def paired_reports(iteration, frozen, sealed, archived, *, witness=False):
    root = ROOT / "experiments/R03" / iteration
    programs = ("decode.py", "range_reader.py", "repeat.py") if witness else ("primary.py", "repeat.py")
    inputs, manifest = sealed_archive(root, frozen, sealed, archived, programs)
    commands = manifest["commands" if witness else "runs"]
    require(set(commands) == {"primary", "repeat"} and manifest["python"], f"{iteration} commands")
    reports = []
    for lane, script in (("primary", programs[0]), ("repeat", "repeat.py")):
        command = commands[lane]
        args = ["-B", script] + (["<temporary-witness>"] if witness else [])
        require(command["exit"] == 0 and command["args"] == args, f"{iteration} {lane} execution")
        for ext in ("stdout", "stderr"):
            name = f"{lane}.{ext}"
            raw = archived_file(root / "runs" / name, archived)
            require(digest(raw) == command["streams"][name], f"{iteration} {name} digest")
            if ext == "stdout":
                reports.append(json.loads(raw))
            else:
                require(not raw, f"{iteration} {lane} diagnostics")
    if witness:
        require(inputs["range_reader.py"] == (root.parent / "I-0020/range_reader.py").read_bytes(),
                f"{iteration} changed range reader")
    return manifest, *reports


def hydra_reports(iteration, frozen, sealed, archived):
    manifest, a, b = paired_reports(iteration, frozen, sealed, archived, witness=True)
    # These are commitments to the discarded witness and range logs. The
    # verifier neither reconstructs samples nor authenticates a whole file.
    footer = read(ROOT / "experiments/R03/I-0020/runs/decode.stdout")
    require(manifest["witness_sha256"] == a["witness_sha256"] == b["witness_sha256"]
            and re.fullmatch("[0-9a-f]{64}", a["witness_sha256"])
            and b["shared_decoder"] == "PyArrow" and manifest["python"] == a["python"]
            and not a["errors"] and a["group"] == 0 and 0 < a["decoded_rows"] <= 1048576
            and all(a[k] == footer[k] for k in ("python", "machine", "pyarrow", "url", "length", "specimen")),
            f"{iteration} witness, environment or identity")
    audit = a["audit"]
    require(0 < len(audit) == a["requests"] <= 160
            and sum(r["bytes"] for r in audit) == a["bytes_read"] <= 48 << 20
            and audit[0]["start"] == footer["suffix"]["start"]
            and audit[0]["end"] == a["length"] - 1
            and audit[0]["sha256"] == a["suffix_sha256"] == footer["suffix"]["sha256"],
            f"{iteration} range budget or suffix")
    for number, request in enumerate(audit, 1):
        start, end = request["start"], request["end"]
        require(request["request"] == number and request["attempt"] == 1 and request["status"] == 206
                and 0 <= start <= end < a["length"] and request["bytes"] == end - start + 1 <= 1 << 20
                and request["content_range"] == f"bytes {start}-{end}/{a['length']}"
                and request["range_sha256"] == request["sha256"]
                and re.fullmatch("[0-9a-f]{64}", request["sha256"]),
                f"{iteration} range {number}")
    return manifest, a, b


def check_hydra_samples():
    _, a, b = hydra_reports("I-0021", "eac7387", "fe6259c", "eedc1e8")
    identity = dict(dev_uid=240022, unit_id=6, chl_id=4, test_id=2818574758)
    require(a["target"] == list(identity.values()) and a["stop"] == "witness_cap"
            and a["selected_rows"] == b["selected_rows"] == 16383
            and a["censored_after"] and b["censored_after"] and not a["censored_before"]
            and not b["censored_before"] and a["eligibility"] == b["ambient"] == "unknown"
            and not any((a["normalization_025P_verified"], b["normalization_verified"],
                         b["A_verified"], b["B_verified"]))
            and len(a["runs"]) == len(b["runs"]) == 18, "I-0021 coverage or eligibility")
    exact = ("group", "Cycle [#]", "step_id", "step_type", "step_changecount", "count",
             "start_row", "end_row", "start_ms", "end_ms", "start_step_s", "end_step_s",
             "dt_min_ms", "dt_max_ms", "censored_before", "censored_after", "null_mask_sha256")
    cursor = 345852
    windows = []
    for x, y in zip(a["runs"], b["runs"]):
        require(all(x[k] == y[k] == value for k, value in identity.items())
                and all(x[k] == y[k] for k in exact) and x["group"] == 0
                and x["start_row"] == cursor and x["end_row"] == cursor + x["count"] - 1
                and 29 <= x["step_id"] <= 32 and len(x["null_mask_sha256"]) == 15
                and x["finite_electrical_rows"] == y["finite_triples"]
                and x["stats"].keys() == y["stats"].keys() and len(x["stats"]) == 4,
                f"I-0021 identity or masks at {cursor}")
        values = [(x[k], y[k]) for k in ("max_abs_p_minus_vi", "max_abs_p_plus_vi")]
        for name, stats in x["stats"].items():
            other = y["stats"][name]
            counts = ("finite", "null", "nonfinite")
            require(sum(stats[k] for k in counts) == x["count"]
                    and all(stats[k] == other[k] for k in counts), f"I-0021 counts: {name}")
            values.extend((stats[k], other[k]) for k in ("min", "max", "mean"))
        require(all(abs(v - ref) <= 1e-10 * max(1, abs(ref)) for v, ref in values),
                f"I-0021 numerical summaries at {cursor}")
        if x["step_id"] == 31 and x["count"] > 1:
            windows.append(x)
        cursor = x["end_row"] + 1
    require(cursor == 362235 and [w["start_row"] for w in windows] == [349496, 356931],
            "I-0021 step-31 intervals")

    manifest, p, q = hydra_reports("I-0024", "6bfe222", "8ff8efe", "73d7665")
    require(p["identity"] == dict(identity, step_id=31) and p["passed"] and q["passed"]
            and manifest["agreement"] and all(manifest["checks"].values()), "I-0024 identity")
    for source, x, y in zip(windows, p["windows"], q["windows"], strict=True):
        require(all(source[k] == x[k] == y[k] for k in ("start_row", "end_row", "count"))
                and source["count"] == 2889 and source["dt_min_ms"] == source["dt_max_ms"] == 1000
                and source["start_step_s"] == 1 and source["end_step_s"] == 2889
                and all(source[k] == y[k] for k in ("start_ms", "end_ms"))
                and y["end_ms"] - y["start_ms"] == 2888000, "I-0024 source window alignment")
        for row in (x, y):
            utc = row["utc_Wh"]
            require(row["status"] == "resolved" and row["passed"] and utc < 0 and row["delta_Wh"] < 0
                    and row["utc_span_s"] == row["step_span_s"] == 2888
                    and abs(utc - row["step_Wh"]) <= 1e-10
                    and abs(abs(row["delta_Wh"]) - abs(utc)) / abs(utc) <= 0.005,
                    "I-0024 clock or recorder consistency")
        require(all(abs(x[k] - y[k]) <= 1e-10
                    for k in ("utc_Wh", "step_Wh", "delta_Wh", "relative_mag_error")),
                "I-0024 paired numerical summaries")
    print("I-0021 and I-0024 witness digests, range logs, 18 runs and two partial windows verified.")


def check_hydra_codebook():
    root = ROOT / "experiments/R03/I-0022"
    protocol = archived_protocol("R03", "I-0022", "PROTOCOL.md", "c65c7f0")
    queries = re.findall(r"^- `([^`]+)`$", protocol, re.MULTILINE)
    result = archived_file(root / "RESULT.md", "cfeada6", text=True).decode("utf-8")
    seals = dict(re.findall(r"^\| \[[^]]+\]\(([^)]+)\) \| ([0-9a-f]{64}) \|$", result, re.MULTILINE))
    codebook = "1f37003f104dc840f75ae6f93acd973493108472607507235f2af803d71d1a08"
    require(len(queries) == 2 and len(seals) == 4 and codebook in result
            and "outstanding B fields" in result, "I-0022 evidence scope")
    urls = []
    for lane in ("primary", "repeat"):
        for filename in ("hits.csv", "sources.md"):
            name = f"{lane}/{filename}"
            raw = archived_file(root / name, "cfeada6", text=True)
            require(digest(raw) == seals[name], f"I-0022 report hash: {name}")
        notes = (root / lane / "sources.md").read_text(encoding="utf-8")
        with (root / lane / "hits.csv").open(encoding="utf-8", newline="") as src:
            rows = list(csv.DictReader(src))
        require([(r["query"], r["rank"]) for r in rows] ==
                [(queries[0], "1"), (queries[1], "1"), (queries[1], "2")]
                and codebook in notes and "discharge_prate" in notes and "exhausted" in notes,
                f"I-0022 query or codebook: {lane}")
        urls.append([r["url"] for r in rows])
    require(urls[0] == urls[1], "I-0022 ranked URLs")
    print("I-0022 programme provenance verified. Numeric setpoint remains open.")


def check_work_bounds():
    _, reports = discharge_archive("I-0023", "9d1741f", "92e0194", "6bfe222")
    expected = {"sparse": ("41.2", "45.2"), "noisy": ("41", "45.4"),
                "bracket": ("41.2", "49.56"), "rectangle": ("38469.816", "39290.616")}
    for report in reports.values():
        rows = report["cases"]
        require(report["passed"] and set(rows) == set(expected) | {"unknown", "inconsistent"},
                "I-0023 cases")
        for name, bounds in expected.items():
            row = rows[name]
            lo, hi = map(Fraction, bounds)
            require(row["status"] == "bounded" and Fraction(row["lo_J"]) == lo
                    and Fraction(row["hi_J"]) == hi and Fraction(row["width_J"]) == hi - lo,
                    f"I-0023 work interval: {name}")
        require(Fraction(rows["sparse"]["central_trapezoid_J"]) == Fraction("43.2"),
                "I-0023 sampled central estimate")
        for name, status in (("unknown", "abstain"), ("inconsistent", "inconsistent")):
            row = rows[name]
            require(row["status"] == status and row["reason"]
                    and row["lo_J"] is row["hi_J"] is row["width_J"] is None,
                    f"I-0023 missing or inconsistent evidence: {name}")
    print("I-0023 sharp work intervals, inconsistency and abstention verified.")


def check_sequential():
    manifest, a, b = paired_reports("I-0025", "73d7665", "d0189d4", "4e6de2f")
    require(manifest["agreement"] and a["passed"] and b["passed"]
            and not any(manifest["differences"].values()), "I-0025 manifest")
    costs = {"shared-005": "3/20", "shared-010": "9/50", "shared-015": None,
             "independent-005": None, "narrow-005": "9/100"}
    x, y = (indexed(r["scenarios"], "case", {(c,) for c in costs}) for r in (a, b))
    actions = {"3/5", "9/10", "6/5"}
    for case, cost in costs.items():
        p, q = x[case,], y[case,]
        require(p["one"].keys() == actions and p["pairs"].keys() ==
                {f"{i},{j}" for i, j in product(actions, repeat=2)}
                and p["one"] == q["one"] and p["pairs"] == q["pairs"]
                and p["adaptive_cost"] == cost and p["adaptive_gain"] == "0"
                and not q["adaptive_improves"] and
                p["adaptive_early_possible"] == q["adaptive_early_possible"] == (case == "narrow-005"),
                f"I-0025 guarantees or worst-case gain: {case}")
        for policy in ("one", "fixed", "adaptive"):
            require(all(p[policy + suffix] == q[policy + suffix]
                        for suffix in ("_policy", "_cost", "_score")), f"I-0025 policy: {case}")
        for i in actions:
            for left, right in zip(p["adaptive_cells"][i], q["adaptive_cells"][i], strict=True):
                require((Fraction(left["lo"]) + Fraction(left["hi"])) / 2 == Fraction(right["x"])
                        and left["point"] == right["endpoint"] and left["second"] == right["second"],
                        f"I-0025 adaptive cell: {case} {i}")
    print("I-0025 projections and contingent decisions verified. No gain in the five synthetic cases.")


def check_branching():
    manifest, a, b = paired_reports("I-0026", "78eaddb", "874c898", "91a9c13")
    cases = {"nominal", "touching", "held_out"}
    require(manifest["agreement"] and a["passed"] and b["passed"]
            and manifest["cases"] == dict.fromkeys(cases, True)
            and set(a["cases"]) == set(b["cases"]) == cases, "I-0026 manifest")
    ids = ("H00", "H01", "H10", "H11")
    full = ",".join(ids)
    for name in cases:
        p, q = a["cases"][name], b["cases"][name]
        nominal = name == "nominal"
        parts = {"X": ["H00,H01", "H10,H11"], "Y": ["H00,H10,H11", "H01"],
                 "Z": ["H00,H01,H10", "H11"]}
        for action in ("XYZ" if name == "touching" else "" if nominal else "Z"):
            parts[action] = sorted(parts[action] + [full])
        # Restrict the full support sets to each nonempty prior and discard empty cells.
        conditional = {}
        for mask in range(1, 16):
            prior = [h for i, h in enumerate(ids) if mask & (1 << i)]
            conditional[",".join(prior)] = {
                action: sorted({",".join(h for h in prior if h in cell.split(",")) for cell in cells} - {""})
                for action, cells in parts.items()}
        require(p["partitions"] == q["partitions"] == parts and
                p["conditional_partitions"] == q["conditional"] == conditional, f"I-0026 supports {name}")
        for r in (p, q):
            require(r["fixed"] == {s: nominal and s == "XYZ" for s in ("X", "Y", "Z", "XY", "XZ", "YZ", "XYZ")}
                    and r["adaptive_depth"] == (2 if nominal else None)
                    and r["adaptive_root"] == ("X" if nominal else None)
                    and r["adaptive_feasible"] == [False, False, nominal, nominal], f"I-0026 budgets {name}")
        tree = {"action": "X", "branches": {
            pair: {"action": action, "branches": {h: h for h in pair.split(",")}}
            for pair, action in zip(parts["X"], "YZ")}} if nominal else None
        require(p["adaptive_policy"] == tree and q["roots_by_budget"] ==
                ([[], [], ["X"], list("XYZ")] if nominal else [[], [], [], []]), f"I-0026 tree {name}")
    print("I-0026 nominal depth two verified. Both ambiguity controls remain unresolved.")


def check_m1b_editions():
    root = ROOT / "experiments/R03/I-0027"
    protocol = archived_protocol("R03", "I-0027", "PROTOCOL.md", "484a15f")
    result, urls = lineage_screen(root, "67ae8e4", repeat_log=True)
    with (root / "repeat/hits.csv").open(encoding="utf-8", newline="") as src:
        repeat = [row["url"] for row in csv.DictReader(src)]
    require(urls[:3] == repeat[:3] and urls[0] in protocol and len(set(urls[:3])) == 3
            and all(len(set(log)) <= 5 and all(log.count(u) <= 2 for u in log)
                    for log in (urls, repeat)), "I-0027 anchors or retry bounds")
    require("June 2021" in result and "18.50 × 65.15 mm and typical 1.2 Ah" in result
            and "August 2018" in result and "18.40 × 65.15 mm and nominal 1.1 Ah" in result
            and "300749-006" in result and "prevent transferring either dimensions or capacity to the UConn cohort" in result
            and "R03 remains blocked" in result, "I-0027 edition or cohort scope")
    print("I-0027 four report hashes and two bare-cell editions verified. No cohort transfer.")


def check_m1b_publication():
    root = ROOT / "experiments/R03/I-0028"
    protocol = archived_protocol("R03", "I-0028", "PROTOCOL.md", "05b8a05")
    result, _ = lineage_screen(root, "9f69882", repeat_log=True)
    queries = re.findall(r"^- `(.*)`$", protocol, re.MULTILINE)
    expected = [(query, str(rank)) for query in queries for rank in range(1, 6)]
    require(len(queries) == 2, "I-0028 frozen query count")
    for role in ("primary", "repeat"):
        with (root / role / "hits.csv").open(encoding="utf-8", newline="") as src:
            rows = list(csv.DictReader(src))
        require([(row["query"], row["rank"]) for row in rows] == expected, f"I-0028 {role} ranks")
    require("Both extra attempts failed" in result and "No lane accessed an open manuscript" in result
            and "R03 remains blocked" in result, "I-0028 bounded conclusion or repeat deviation")
    print("I-0028 query coverage, report hashes and failed repeat access deviation verified.")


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
    check_observation_choice()
    check_passive_retry()
    check_architecture()
    check_hydra()
    check_hydra_samples()
    check_hydra_codebook()
    check_work_bounds()
    check_sequential()
    check_branching()
    check_m1b_editions()
    check_m1b_publication()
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
