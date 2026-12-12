"""Verify sealed inputs and keep the raw sample witness local and temporary."""
from hashlib import sha256
import json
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
report = {"python": sys.version, "commands": {}}
with TemporaryDirectory(prefix="amperes_hydra_witness_") as folder:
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
            "args": ["-B", name, "<temporary-witness>"],
            "exit": result.returncode,
            "streams": {path: sha256(data).hexdigest() for path, data in streams.items()},
        }
    if witness.is_file():
        report["witness_sha256"] = sha256(witness.read_bytes()).hexdigest()
(output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if all(row.get("exit") == 0 for row in report["commands"].values()) else 1)
