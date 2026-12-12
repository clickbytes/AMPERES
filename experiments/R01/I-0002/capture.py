"""Capture the two registered runs without overwriting earlier evidence."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FILES = ("PROTOCOL.md", "atlas.json", "fixtures.json", "expected.json", "check.py", "capture.py")


def digest(data):
    return sha256(data).hexdigest()


def write_new(path, data):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(data, out, indent=2)
        out.write("\n")


def main():
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip()
    hashes = {name: digest((HERE / name).read_bytes()) for name in FILES}
    seal = HERE / "inputs.json"
    if sys.argv[1:] == ["--seal"]:
        write_new(seal, hashes)
        return
    if sys.argv[1:] or hashes != json.loads(seal.read_text(encoding="utf-8")):
        raise SystemExit("Expected sealed inputs and no arguments")
    for name in (*FILES, seal.name):
        blob = subprocess.check_output(["git", "show", f"HEAD:./{name}"], cwd=HERE)
        if blob != (HERE / name).read_bytes():
            raise SystemExit(f"Working copy differs from committed bytes for {name}")

    folder = HERE / "runs"
    folder.mkdir(exist_ok=False)
    records = []
    for label in ("first", "repeat"):
        record = {"run": label, "utc": datetime.now(timezone.utc).isoformat()}
        with (folder / f"{label}.stdout").open("xb") as out, (folder / f"{label}.stderr").open("xb") as err:
            result = subprocess.run([sys.executable, "check.py"], cwd=HERE, stdout=out, stderr=err)
        record["exit"] = result.returncode
        for stream in ("stdout", "stderr"):
            record[stream] = digest((folder / f"{label}.{stream}").read_bytes())
        records.append(record)

    same = all(records[0][key] == records[1][key] for key in ("exit", "stdout", "stderr"))
    write_new(folder / "manifest.json", {
        "revision": revision, "input_manifest_sha256": digest(seal.read_bytes()),
        "python": sys.version, "system": platform.system(), "release": platform.release(),
        "machine": platform.machine(), "command": "python check.py",
        "runs": records, "identical": same,
    })
    print("Exit codes", [r["exit"] for r in records], "identical", same)
    if not same or any(r["exit"] != 0 for r in records):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
