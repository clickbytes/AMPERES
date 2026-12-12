"""Preserve sealed current-to-power control runs and compare their outputs."""
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sealed = json.loads((root / "sealed.json").read_bytes())
for name, expected in sealed.items():
    if sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Sealed input changed: {name}")

output = root / "runs"
output.mkdir()
results = {}
manifest = {"python": sys.version, "runs": {}, "passed": False}
for lane in ("primary", "repeat"):
    args = ["-B", f"{lane}.py"]
    run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
    (output / f"{lane}.stdout").write_bytes(run.stdout)
    (output / f"{lane}.stderr").write_bytes(run.stderr)
    manifest["runs"][lane] = {"args": args, "exit": run.returncode}
    if run.returncode == 0:
        try:
            data = json.loads(run.stdout)
            if data["passed"] is True and set(data["routes"]) == {"A", "B"}:
                results[lane] = data["routes"]
        except (ValueError, KeyError, TypeError) as error:
            manifest["runs"][lane]["parse_error"] = str(error)

if len(results) == 2:
    checks = {}
    try:
        for route, expected_soc in (("A", 1 / 75), ("B", 2 / 75)):
            primary, repeat = (results[lane][route] for lane in ("primary", "repeat"))
            checks[route] = {
                "event": all(
                    row["event"] == "voltage cutoff" and abs(row["z_end"] - expected_soc) <= 1e-5
                    for row in (primary, repeat)
                ),
                "timing": abs(primary["duration_s"] - repeat["duration_s"]) <= 0.1,
                "energy": abs(primary["out_J"] - repeat["out_J"]) <= 0.5,
                "ledger": all(
                    math.isfinite(row["duration_s"]) and row["duration_s"] > 0
                    and abs(row["out_J"] - 2.16 * row["duration_s"]) <= 0.5
                    for row in (primary, repeat)
                ),
            }
        checks["ordering"] = {
            lane: all(rows["A"][key] > rows["B"][key] for key in ("duration_s", "out_J"))
            for lane, rows in results.items()
        }
        manifest["checks"] = checks
        manifest["passed"] = all(all(row.values()) for row in checks.values())
    except (KeyError, TypeError, ValueError) as error:
        manifest["score_error"] = str(error)
(output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if manifest["passed"] else 1)
