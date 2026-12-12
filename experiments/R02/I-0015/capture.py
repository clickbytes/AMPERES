"""Verify hashes, capture independent executions and compare frozen cases."""
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCHEMES = ("T", "U", "M", "A", "B", "C")
W0 = 2 * 2.16 * 3600
KEYS = set(product(SCHEMES, (0, 0.25), (1, 0.5), (0, 0.1), ("grid",)))
KEYS |= {(scheme, 0, 8, 0, "onset") for scheme in SCHEMES}
KEYS.add(("T", 0, 1, 0, "equality"))


def load_cases(data):
    rows = data["cases"]
    cases = {
        tuple(row[k] for k in ("scheme", "h_ratio", "p_ratio", "m", "probe")): row
        for row in rows
    }
    if data["passed"] is not True or len(rows) != len(KEYS) or set(cases) != KEYS:
        raise ValueError("Incomplete or failed lane")
    return cases


def score(lanes):
    primary, repeat = (lanes[key] for key in ("primary", "repeat"))
    delta = max(abs(primary[k]["duration_s"] - repeat[k]["duration_s"]) for k in KEYS)
    closure = max(
        abs(math.fsum([*(r[f] for f in ("out_J", "loss_J", "residual_J", "hold_loss_J", "debit_J")), -W0]))
        for cases in lanes.values() for r in cases.values()
    )
    checks = {
        "timing": delta <= 0.1,
        "closure": closure <= 0.5,
        "classification": all(primary[k]["full"] == repeat[k]["full"] for k in KEYS),
    }
    for lane, cases in lanes.items():
        check = {s: cases[(s, 0.25, 1, 0, "grid")]["full"] for s in SCHEMES}
        checks[lane] = (
            all(check[s] == (s in {"U", "M", "C"}) for s in SCHEMES)
            and not cases[("C", 0.25, 1, 0.1, "grid")]["full"]
            and cases[("T", 0, 1, 0, "equality")]["full"]
            and all(cases[(s, 0, 8, 0, "onset")]["duration_s"] == 0 for s in SCHEMES)
            and all(
                cases[("M", h, p, m, "grid")]["out_J"] + 1e-8 >= cases[(s, h, p, m, "grid")]["out_J"]
                for s, h, p, m in product("ABC", (0, 0.25), (1, 0.5), (0, 0.1))
            )
        )
    return checks, delta, closure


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
                cases[lane] = load_cases(json.loads(run.stdout))
            except (TypeError, ValueError, KeyError) as error:
                report["runs"][lane]["error"] = str(error)
    if len(cases) == 2:
        try:
            checks, timing, closure = score(cases)
            report.update(checks=checks, max_duration_error_s=timing, max_closure_J=closure,
                          passed=all(checks.values()))
        except (TypeError, ValueError, KeyError) as error:
            report["score_error"] = str(error)
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
