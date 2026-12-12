"""Verify sealed inputs and preserve the joint architecture bound runs."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
KEYS = {(h, l, b) for h in (0.25, 0.5) for l, b in ((1, 1), (4, 4), (1, 4), (1, 2))}


def load_rows(data):
    rows = data["cases"]
    keys = ("h_ratio", "l", "b")
    result = {tuple(row[key] for key in keys): row for row in rows}
    if len(rows) != len(KEYS) or set(result) != KEYS:
        raise ValueError("Missing or repeated cases")
    return result


def within(value, lower, upper):
    return (lower <= upper and upper - lower <= Fraction("1e-8")
            and float(lower) - 1e-12 <= value <= float(upper) + 1e-12)


def main():
    seal = json.loads((ROOT / "sealed.json").read_bytes())
    for name, digest in seal.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed input: {name}")
    output = ROOT / "runs"
    output.mkdir()
    report = {"python": sys.version, "runs": {}, "computational_agreement": False}
    cases = {}
    for lane in ("primary", "repeat"):
        args = ["-B", f"{lane}.py"]
        run = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True)
        (output / f"{lane}.stdout").write_bytes(run.stdout)
        (output / f"{lane}.stderr").write_bytes(run.stderr)
        report["runs"][lane] = {"args": args, "exit": run.returncode}
        if not run.returncode:
            try:
                cases[lane] = load_rows(json.loads(run.stdout))
            except (TypeError, ValueError, KeyError) as error:
                report["runs"][lane]["error"] = str(error)
    if len(cases) == 2:
        comparisons = []
        for key in sorted(KEYS):
            estimate, exact = (cases[lane][key] for lane in ("primary", "repeat"))
            lo, hi, margin_lo, margin_hi = (
                Fraction(exact[name]) for name in ("upper_lo", "upper_hi", "margin_lo", "margin_hi")
            )
            comparisons.append({
                "key": key,
                "agreement": within(estimate["upper"], lo, hi)
                and within(estimate["full_margin"], margin_lo, margin_hi),
                "gross_exclusion": hi < Fraction(1, 2),
                "single_module_witness": margin_lo >= 0,
            })
        report["comparisons"] = comparisons
        report["computational_agreement"] = all(row["agreement"] for row in comparisons)
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if report["computational_agreement"] else 1


if __name__ == "__main__":
    sys.exit(main())
