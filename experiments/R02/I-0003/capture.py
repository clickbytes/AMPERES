"""Preserve registered R02 inputs and raw outputs without editing earlier runs."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys

from compare import check

HERE = Path(__file__).resolve().parent
METHODS = ("analytic", "numeric", "controls")
INPUTS = ("PROTOCOL.md", "capture.py", "compare.py", "analytic.py", "numeric.py", "controls.py",
          "derivation.md", "numerical-method.md", "control-design.md")


def save(path, data):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(data, out, sort_keys=True, indent=2)
        out.write("\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=HERE)


def main():
    seal = HERE / "inputs.json"
    hashes = {name: digest(HERE / name) for name in INPUTS}
    if sys.argv[1:] == ["--seal"]:
        save(seal, hashes)
        return
    if sys.argv[1:] or hashes != json.loads(seal.read_bytes()):
        raise SystemExit("Unsealed inputs or invalid arguments")
    for name in (*INPUTS, seal.name):
        if (HERE / name).read_bytes() != git("show", "HEAD:./" + name):
            raise SystemExit(f"Uncommitted input: {name}")
    root = HERE / "runs"
    root.mkdir(exist_ok=False)
    report = {"revision": git("rev-parse", "HEAD").decode().strip(),
              "seal_sha256": digest(seal), "python": sys.version,
              "system": [platform.system(), platform.release(), platform.machine()],
              "runs": {}, "comparison": {}}
    for label in ("first", "repeat"):
        folder = root / label
        folder.mkdir()
        entries = report["runs"][label] = {}
        for name in METHODS:
            out, err = [folder / f"{name}.{suffix}" for suffix in ("stdout", "stderr")]
            entry = entries[name] = {"utc": datetime.now(timezone.utc).isoformat(),
                                     "command": f"python {name}.py"}
            with out.open("xb") as stdout, err.open("xb") as stderr:
                result = subprocess.run([sys.executable, name + ".py"], cwd=HERE,
                                        stdout=stdout, stderr=stderr)
            entry.update(exit=result.returncode, stdout=digest(out), stderr=digest(err))
        try:
            report["comparison"][label] = check(folder)
        except (ValueError, KeyError, TypeError, IndexError) as failure:
            report["comparison"][label] = {"error": str(failure)}
    runs = report["runs"]
    report["identical"] = all(runs["first"][m][k] == runs["repeat"][m][k]
                              for m in METHODS for k in ("exit", "stdout", "stderr"))
    save(root / "manifest.json", report)
    print(report["comparison"], "identical", report["identical"])
    if (not report["identical"] or any("error" in r for r in report["comparison"].values())
            or any(e["exit"] for group in runs.values() for e in group.values())):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
