"""Verify sealed inputs and record the independent sharing calculations."""
from hashlib import sha256
import json
import math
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
report = {"python": sys.version, "runs": {}, "passed": False}
results = {}
keys = {"0", "0.25", "0.5", "0.75", "1", "equality", "insufficient"}
for lane in ("primary", "repeat"):
    args = ["-B", f"{lane}.py"]
    run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
    (output / f"{lane}.stdout").write_bytes(run.stdout)
    (output / f"{lane}.stderr").write_bytes(run.stderr)
    report["runs"][lane] = {"args": args, "exit": run.returncode}
    if not run.returncode:
        try:
            data = json.loads(run.stdout)
            rows = {r["case"]: r for r in data["cases"]}
            if len(data["cases"]) == len(keys) and set(rows) == keys and data["passed"] is True:
                results[lane] = (rows, float(data["extended_margin"]))
        except (ValueError, KeyError, TypeError) as error:
            report["runs"][lane]["error"] = str(error)
if len(results) == 2:
    primary, repeat = (results[name][0] for name in ("primary", "repeat"))
    errors = {
        key: max(abs(float(primary[key][field]) - float(repeat[key][field]))
                 for field in ("low_end", "high_end", "margin"))
        for key in sorted(keys)
    }
    report["max_case_error"] = max(errors.values())
    report["extended_margin_error"] = abs(results["primary"][1] - results["repeat"][1])
    report["passed"] = (
        all(math.isfinite(x) and x <= 1e-6 for x in (*errors.values(), report["extended_margin_error"]))
        and all(primary[key]["full"] == repeat[key]["full"] for key in keys)
    )
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["passed"] else 1)
