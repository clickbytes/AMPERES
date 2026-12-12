"""Verify code and keep the raw HYDRA recorder witness temporary."""
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
sealed = json.loads((root / "sealed.json").read_bytes())
for name, digest in sealed.items():
    if sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError(f"Changed input: {name}")
output = root / "runs"
output.mkdir()
report = {"python": sys.version, "commands": {}, "agreement": False}
results = {}
with TemporaryDirectory(prefix="amperes_hydra_work_") as folder:
    witness = Path(folder) / "witness.json"
    for role, name in (("primary", "decode.py"), ("repeat", "repeat.py")):
        if role == "repeat" and not witness.is_file():
            report["commands"][role] = {"status": "no_witness"}
            continue
        args = ["-B", name, str(witness)]
        result = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
        streams = {f"{role}.stdout": result.stdout, f"{role}.stderr": result.stderr}
        for path, data in streams.items():
            (output / path).write_bytes(data)
        report["commands"][role] = {
            "args": ["-B", name, "<temporary-witness>"], "exit": result.returncode,
            "streams": {path: sha256(data).hexdigest() for path, data in streams.items()},
        }
        try:
            data = json.loads(result.stdout)
            windows = data["windows"]
            rows = {r["start_row"]: r for r in windows}
            if len(windows) == 2 and set(rows) == {349496, 356931}:
                results[role] = rows
        except (ValueError, KeyError, TypeError) as error:
            report["commands"][role]["error"] = str(error)
    if witness.is_file():
        report["witness_sha256"] = sha256(witness.read_bytes()).hexdigest()

if len(results) == 2:
    primary, repeat = (results[name] for name in ("primary", "repeat"))
    checks = {}
    for key in sorted(primary):
        a, b = primary[key], repeat[key]
        checks[key] = all(a[field] == b[field] for field in ("status", "count", "end_row", "passed"))
        for field in ("utc_span_s", "step_span_s", "utc_Wh", "step_Wh", "delta_Wh", "relative_mag_error"):
            lhs, rhs = a[field], b[field]
            checks[key] &= (
                lhs is None and rhs is None
                or lhs is not None and rhs is not None and math.isfinite(float(lhs))
                and abs(float(lhs) - float(rhs)) <= 1e-10
            )
    report["checks"] = checks
    report["agreement"] = all(checks.values())
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["agreement"] and all(row.get("exit") == 0 for row in report["commands"].values()) else 1)
