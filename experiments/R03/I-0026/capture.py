"""Verify seals and compare the two exact branching controls."""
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
fields = ("partitions", "fixed", "adaptive_depth", "adaptive_root", "adaptive_feasible")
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
        cases = data["cases"]
        if set(cases) == {"nominal", "touching", "held_out"} and data["passed"] is True:
            results[lane] = {
                name: (tuple(row[field] for field in fields),
                       row["conditional_partitions" if lane == "primary" else "conditional"])
                for name, row in cases.items()
            }
    except (ValueError, KeyError, TypeError) as error:
        report["runs"][lane]["error"] = str(error)
if len(results) == 2:
    report["cases"] = {
        name: values == results["repeat"][name] for name, values in results["primary"].items()
    }
    report["agreement"] = all(report["cases"].values())
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["agreement"] and all(row["exit"] == 0 for row in report["runs"].values()) else 1)
