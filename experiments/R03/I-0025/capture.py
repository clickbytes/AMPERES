"""Verify sealed inputs and compare exact sequential-observation summaries."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sealed = json.loads((root / "sealed.json").read_bytes())
for name, digest in sealed.items():
    if sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError(f"Changed input: {name}")
output = root / "runs"
output.mkdir()
report = {"python": sys.version, "runs": {}, "agreement": False}
results = {}
keys = {"shared-005", "shared-010", "shared-015", "independent-005", "narrow-005"}
fields = (
    "one", "pairs", "one_cost", "fixed_cost", "adaptive_cost", "one_score",
    "fixed_score", "adaptive_score", "one_policy", "fixed_policy", "adaptive_policy",
    "adaptive_early_possible",
)
for lane in ("primary", "repeat"):
    args = ["-B", f"{lane}.py"]
    run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
    streams = {f"{lane}.stdout": run.stdout, f"{lane}.stderr": run.stderr}
    for path, data in streams.items():
        (output / path).write_bytes(data)
    report["runs"][lane] = {
        "args": args,
        "exit": run.returncode,
        "streams": {path: sha256(data).hexdigest() for path, data in streams.items()},
    }
    try:
        data = json.loads(run.stdout)
        rows = data["scenarios"]
        scenarios = {row["case"]: {field: row[field] for field in fields} for row in rows}
        if len(rows) == len(keys) and set(scenarios) == keys:
            results[lane] = scenarios
    except (ValueError, KeyError, TypeError) as error:
        report["runs"][lane]["error"] = str(error)
if len(results) == 2:
    report["differences"] = {
        case: [k for k in fields if results["primary"][case][k] != results["repeat"][case][k]]
        for case in sorted(keys)
    }
    report["agreement"] = not any(report["differences"].values())
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["agreement"] and all(row["exit"] == 0 for row in report["runs"].values()) else 1)
