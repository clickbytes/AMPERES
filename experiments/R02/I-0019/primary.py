"""Closed-form endpoint bounds for the frozen two-module fixtures."""
import json
import math
import sys

LOW_RETENTION, HIGH_RETENTION = 0.80, 0.51
LOW_CEILING, HIGH_CEILING = 1.0, 4.0


def endpoint(case, fraction, load):
    low_initial = fraction * LOW_RETENTION
    high_initial = (1 - fraction) * HIGH_RETENTION
    critical_stock = load / LOW_CEILING
    transition_time = max(0.0, (low_initial - critical_stock) / load)
    if transition_time >= 1:
        low_end = low_initial - load
    else:
        stock_at_transition = min(low_initial, critical_stock)
        low_end = stock_at_transition * math.exp(-LOW_CEILING * (1 - transition_time))
    high_end = high_initial - (load - (low_initial - low_end))
    margin = LOW_CEILING * low_end + HIGH_CEILING * high_end - load
    closed = math.fsum((low_end, high_end, load, -low_initial, -high_initial))
    full = min(low_end, high_end, margin) >= -1e-14
    return {
        "case": case,
        "low_end": low_end,
        "high_end": high_end,
        "margin": margin,
        "closure": closed,
        "full": full,
    }


def main():
    cases = [endpoint(f"{fraction:g}", fraction, 0.41) for fraction in (0, 0.25, 0.5, 0.75, 1)]
    cases.extend((endpoint("equality", 1, 0.40), endpoint("insufficient", 0.5, 0.70)))
    extended_margin = 4 * (math.exp(-0.5) - 0.5) - 0.5
    by_id = {row["case"]: row for row in cases}
    checks = {
        "extended_exclusion": extended_margin < 0,
        "isolated_failures": not by_id["0"]["full"] and not by_id["1"]["full"],
        "mixed_witness": by_id["0.5"]["full"],
        "equality": by_id["equality"]["full"] and abs(by_id["equality"]["margin"]) <= 1e-14,
        "insufficient": not by_id["insufficient"]["full"]
        and by_id["insufficient"]["low_end"] + by_id["insufficient"]["high_end"] < 0,
        "closure": all(abs(row["closure"]) <= 1e-10 for row in cases),
    }
    passed = all(checks.values())
    print(json.dumps({"passed": passed, "cases": cases, "extended_margin": extended_margin, "checks": checks},
                     sort_keys=True, allow_nan=False))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
