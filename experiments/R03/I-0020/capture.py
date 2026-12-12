"""Verify the frozen decoder and record the scoped metadata retrieval."""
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
args = ["-B", "decode.py"]
run = subprocess.run([sys.executable, *args], cwd=root, capture_output=True)
streams = {"decode.stdout": run.stdout, "decode.stderr": run.stderr}
for name, content in streams.items():
    (output / name).write_bytes(content)
manifest = {"python": sys.version, "args": args, "exit": run.returncode,
            "streams": {name: sha256(content).hexdigest() for name, content in streams.items()}}
(output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
sys.exit(run.returncode)
