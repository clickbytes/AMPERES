"""Seal and then preserve two registered runs without overwrites."""

import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    with path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    paths = ["PROTOCOL.md", "arithmetic.py", "capture.py", "../../../data/reference.json",
             "../../../docs/BENCHMARK.md", "../../../docs/DATA_MODEL.md", "../../../docs/PHYSICS.md"]
    inputs = {name: digest(HERE / name) for name in paths}
    seal = HERE / "inputs.json"
    if sys.argv[1:] == ["--seal"]:
        save(seal, inputs)
        sys.exit(0)
    if sys.argv[1:] or inputs != json.loads(seal.read_bytes()):
        raise SystemExit("Check input seal")
    folder = HERE / "runs"
    folder.mkdir(exist_ok=False)
    report = {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip(),
              "python": sys.version, "system": [platform.system(), platform.release(), platform.machine()],
              "input_manifest_sha256": digest(seal), "command": "python arithmetic.py", "runs": []}
    for label in ("first", "repeat"):
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        proc = subprocess.run([sys.executable, "arithmetic.py"], cwd=HERE, capture_output=True)
        record = {"run": label, "utc": now, "exit": proc.returncode}
        for stream in ("stdout", "stderr"):
            path = folder / f"{label}.{stream}"
            with path.open("xb") as f:
                f.write(getattr(proc, stream))
            record[stream] = digest(path)
        report["runs"].append(record)
    a, b = report["runs"]
    report["identical"] = all(a[k] == b[k] for k in ("exit", "stdout", "stderr"))
    save(folder / "manifest.json", report)
    print(report)
    sys.exit(0 if report["identical"] and not a["exit"] else 1)
