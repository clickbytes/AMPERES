"""Verify exact agreement between the sealed observation-choice methods."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
GRID = set(product(("1/200", "3/100", "2/25"), ("0", "1/40", "1/10"), ("1", "8")))
ACTIONS = {
    f"{z},{i}"
    for z, i in product(("1/4", "1/2", "3/4"), ("3/5", "9/10", "6/5", "3/2", "9/5"))
} | {"abstain"}
FIELDS = ("winner", "score", "fixed_score", "optional_score", "regret", "fixed_regret")


def canonical(data):
    rows = data["scenarios"]
    cases = {}
    for row in rows:
        key = tuple(str(Fraction(row[name])) for name in ("sigma", "epsilon", "lambda"))
        actions = {
            entry["action"]: tuple(entry[k] for k in ("feasible", "guarantee", "cost", "score"))
            for entry in row["actions"]
        }
        if key in cases or len(row["actions"]) != len(ACTIONS) or set(actions) != ACTIONS:
            raise ValueError(f"Unexpected scenario structure: {key}")
        cases[key] = (tuple(row[k] for k in FIELDS), tuple(sorted(row["ties"])), actions)
    if set(cases) != GRID or data["passed"] is not True:
        raise ValueError("Incomplete scenarios or lane failed checks")
    return cases


def main():
    seal = json.loads((ROOT / "sealed.json").read_bytes())
    for name, digest in seal.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed input: {name}")
    output = ROOT / "runs"
    output.mkdir()
    report = {"python": sys.version, "runs": {}, "passed": False}
    cases = {}
    for lane in ("primary", "repeat"):
        args = ["-B", f"{lane}.py"]
        run = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True)
        (output / f"{lane}.stdout").write_bytes(run.stdout)
        (output / f"{lane}.stderr").write_bytes(run.stderr)
        report["runs"][lane] = {"args": args, "exit": run.returncode}
        if not run.returncode:
            try:
                cases[lane] = canonical(json.loads(run.stdout))
            except (TypeError, ValueError, KeyError) as error:
                report["runs"][lane]["error"] = str(error)
    if len(cases) == 2:
        unequal = [key for key in sorted(GRID) if cases["primary"][key] != cases["repeat"][key]]
        report["unequal_scenarios"] = unequal
        report["passed"] = not unequal
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
