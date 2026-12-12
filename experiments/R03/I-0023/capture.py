"""Verify the frozen work-envelope programs and preserve paired results."""
from fractions import Fraction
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
report = {"python": sys.version, "runs": {}, "passed": False}
results = {}
for lane in ("primary", "repeat"):
    args = ["-B", f"{lane}.py"]
    run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
    for extension, stream in (("stdout", run.stdout), ("stderr", run.stderr)):
        (output / f"{lane}.{extension}").write_bytes(stream)
    report["runs"][lane] = {"args": args, "exit": run.returncode}
    if not run.returncode:
        try:
            data = json.loads(run.stdout)
            cases = data["cases"]
            if data["passed"] is True and set(cases) == {"sparse", "noisy", "bracket", "rectangle", "inconsistent", "unknown"}:
                results[lane] = cases
        except (ValueError, KeyError, TypeError) as error:
            report["runs"][lane]["error"] = str(error)
if len(results) == 2:
    primary, repeat = (results[name] for name in ("primary", "repeat"))
    checks = {}
    for key in sorted(primary):
        a, b = primary[key], repeat[key]
        checks[key] = a["status"] == b["status"]
        if a["status"] == "bounded" and b["status"] == "bounded":
            checks[key] &= all(
                abs(Fraction(a[field]) - Fraction(b[field])) <= Fraction("1e-10")
                for field in ("lo_J", "hi_J")
            )
        else:
            checks[key] &= all(row[field] is None for row in (a, b) for field in ("lo_J", "hi_J"))
    report["checks"] = checks
    report["passed"] = all(checks.values())
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if report["passed"] else 1)
