"""Replay the published offline controls from the current Git revision."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
R02 = ("I-0008", "I-0015", "I-0016", "I-0017", "I-0019")
R03 = ("I-0010", "I-0011", "I-0013", "I-0014", "I-0023", "I-0025", "I-0026")
FAILED = {"I-0010", "I-0015"}


def published(path):
    return subprocess.check_output(
        ["git", "cat-file", "--filters", f"HEAD:{path.as_posix()}"], cwd=ROOT
    )


def replay(stage, iteration, scratch):
    source = Path("experiments") / stage / iteration
    local = scratch / source
    local.mkdir(parents=True)
    seal = published(source / "sealed.json")
    (local / "sealed.json").write_bytes(seal)
    for name in json.loads(seal):
        if Path(name).name != name:
            raise ValueError(f"Unexpected sealed name: {name}")
        (local / name).write_bytes(published(source / name))

    run = subprocess.run([sys.executable, "-B", "capture.py"], cwd=local, capture_output=True)
    expected = int(iteration in FAILED)
    if run.returncode != expected:
        raise RuntimeError(f"{iteration} expected exit {expected}, got {run.returncode}: {run.stderr!r}")

    for lane in ("primary", "repeat"):
        for extension in ("stdout", "stderr"):
            name = f"{lane}.{extension}"
            expected_stream = published(source / "runs" / name)
            actual_stream = (local / "runs" / name).read_bytes()
            if iteration == "I-0010" and name == "repeat.stderr":
                # Traceback paths point to the checkout or temporary replay directory.
                matched = actual_stream.splitlines()[-1:] == expected_stream.splitlines()[-1:]
            else:
                matched = actual_stream == expected_stream
            if not matched:
                raise ValueError(f"Replayed stream differs: {iteration}/{name}")
    print(f"{iteration} reproduced (exit {expected})")


if __name__ == "__main__":
    with TemporaryDirectory(prefix="amperes_replay_") as folder:
        for group, iterations in (("R02", R02), ("R03", R03)):
            for item in iterations:
                replay(group, item, Path(folder))
