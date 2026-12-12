"""Verify sealed inputs, preserve both executions and score frozen criteria."""
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
EVENTS = {
    "ideal": "empty", "resistive": "empty", "voltage": "voltage cutoff",
    "fold": "fold", "onset": "voltage cutoff", "infeasible": "infeasible",
    "device": "empty", "invalid": "invalid",
}
ENERGIES = ("cell_J", "out_J", "source_J", "heat_J", "aux_J", "conversion_J")
METRICS = {
    "duration_s": 0.1, "z_end": 1e-5, "charge_C": 0.01,
    **dict.fromkeys(ENERGIES, 0.5),
}


def score(lanes):
    results = {}
    for name, expected in EVENTS.items():
        primary, repeat = (lanes[lane][name] for lane in ("primary", "repeat"))
        row = {"event_class": primary["event"] == repeat["event"] == expected}
        if name == "invalid":
            row["undefined"] = all(run[key] is None for run in (primary, repeat) for key in METRICS)
        else:
            row["agreement"] = all(
                math.isfinite(run[key]) for run in (primary, repeat) for key in METRICS
            ) and all(abs(primary[k] - repeat[k]) <= tol for k, tol in METRICS.items())
            for label, run in (("primary", primary), ("repeat", repeat)):
                dt = run["duration_s"]
                cell_power = 2.52 if name == "device" else 2.16
                aux_power = 0.12 if name == "device" else 0
                conversion_power = 0.24 if name == "device" else 0
                row[label] = (
                    abs(run["charge_C"] - 10800 * (1 - run["z_end"])) <= 0.01
                    and abs(run["source_J"] - run["cell_J"] - run["heat_J"]) <= 0.5
                    and abs(run["cell_J"] - run["out_J"] - run["aux_J"] - run["conversion_J"]) <= 0.5
                    and abs(run["cell_J"] - cell_power * dt) <= 0.5
                    and abs(run["out_J"] - 2.16 * dt) <= 0.5
                    and abs(run["aux_J"] - aux_power * dt) <= 0.5
                    and abs(run["conversion_J"] - conversion_power * dt) <= 0.5
                )
                if name in {"onset", "infeasible"}:
                    row[label] &= dt == 0 and run["out_J"] == 0
                else:
                    row[label] &= dt > 0
                if name in {"ideal", "resistive", "device"}:
                    exact = 10800 * (3.6 + math.sqrt(3.6**2 - 4 * (0 if name == "ideal" else 0.1) * cell_power)) / (2 * cell_power)
                    row[f"{label}_constant_oracle"] = abs(dt - exact) <= 0.1
        results[name] = row
    return results


def main():
    seal = json.loads((ROOT / "sealed.json").read_bytes())
    for name, expected in seal.items():
        if sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Sealed input changed: {name}")
    output = ROOT / "runs"
    output.mkdir()
    report = {"python": sys.version, "runs": {}, "passed": False}
    lanes = {}
    for lane in ("primary", "repeat"):
        args = ["-B", f"{lane}.py"]
        run = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True)
        (output / f"{lane}.stdout").write_bytes(run.stdout)
        (output / f"{lane}.stderr").write_bytes(run.stderr)
        report["runs"][lane] = {"args": args, "status": run.returncode}
        if not run.returncode:
            try:
                data = json.loads(run.stdout)
                if set(data) == set(EVENTS):
                    lanes[lane] = data
            except (TypeError, ValueError):
                report["runs"][lane]["parse_failed"] = True
    if len(lanes) == 2:
        try:
            report["checks"] = score(lanes)
            report["passed"] = all(all(row.values()) for row in report["checks"].values())
        except (KeyError, TypeError, ValueError) as error:
            report["score_error"] = str(error)
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
