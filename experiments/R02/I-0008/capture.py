"""Verify sealed inputs and preserve both independent executions."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sealed = json.loads((root / "sealed.json").read_text(encoding="utf-8"))
for name, expected in sealed.items():
    if sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Sealed input changed: {name}")

out = root / "runs"
out.mkdir(exist_ok=False)
metadata = {"python": sys.version, "executions": {}}
cases = {}
for lane in ("primary", "repeat"):
    args = ["-B", f"{lane}.py"]
    run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
    (out / f"{lane}.stdout").write_bytes(run.stdout)
    (out / f"{lane}.stderr").write_bytes(run.stderr)
    metadata["executions"][lane] = {"args": args, "status": run.returncode}
    if run.returncode == 0:
        data = json.loads(run.stdout)
        if data.get("passed") is True:
            cases[lane] = {
                (r["route"], r["h_s"], r["P_W"]): r for r in data["cases"]
            }

if len(cases) == 2 and len(cases["primary"]) == 20 and cases["primary"].keys() == cases["repeat"].keys():
    for metric in ("duration_s", "delivered_J", "residual_J"):
        metadata[f"max_error_{metric}"] = max(
            abs(entry[metric] - cases["repeat"][key][metric])
            for key, entry in cases["primary"].items()
        )
    metadata["passed"] = all(
        metadata[f"max_error_{metric}"] <= 1e-6
        for metric in ("duration_s", "delivered_J", "residual_J")
    )
else:
    metadata["passed"] = False
(out / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if metadata["passed"] else 1)
