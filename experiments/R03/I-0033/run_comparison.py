"""Load the pinned pair using the frozen intake without saving raw exports."""

import runpy
from pathlib import Path

from compare import EXPECTED, report


def main():
    previous = Path(__file__).resolve().parents[1] / "I-0032" / "intake.py"
    intake = runpy.run_path(str(previous))["main"]
    exports = []

    def collect(data):
        exports.append(data)
        return {"collected_for_comparison": True}

    # Replace the summary sink in the isolated invocation. Keep the frozen
    # range budget, entry selection, checksum checks and file decoding.
    intake.__globals__["summarize"] = collect
    intake()
    if len(exports) != len(EXPECTED):
        raise ValueError("Frozen intake did not return both exports")
    report(exports)


if __name__ == "__main__":
    main()
