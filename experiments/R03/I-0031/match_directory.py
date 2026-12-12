"""Verify the repeated catalogue ranges and group matching test filenames."""

import hashlib
import re
import runpy
from pathlib import Path


PARENT = Path(__file__).resolve().parents[1] / "I-0030" / "inspect_directory.py"
TAIL_HASH = "40f2d63ec8ece6dd5914f927c2c0b2f67766885f137f3ca7ff9c8eee98c23d9c"
DIRECTORY_HASH = "4c3be3831eda99e98e5a85344a9dea37e4aab7fd31f4a120c0fb76f351fd51d2"
IDENTITY = re.compile(r"\bExpt\s+(\d+)\s*-\s*cell\s+([A-Z]+)\s*-\s*RPT(\d+)\b", re.I)


def group(names):
    results = {}
    faulty = []
    for path in sorted(names):
        if not path.lower().endswith(".csv"):
            continue
        identities = {
            (int(experiment), cell.upper(), int(test))
            for experiment, cell, test in IDENTITY.findall(path)
        }
        if len(identities) != 1:
            continue
        experiment, cell, test = identities.pop()
        if (experiment, cell, test) == (5, "A", 4):
            faulty.append(path)
        if test != 0:
            continue
        label = path.lower()
        discharge = re.search(r"\bdischarge\b", label)
        charge = re.search(r"\bcharge\b", label)
        if charge:
            continue
        if "gitt" in label:
            kind = "gitt_discharge" if discharge else "gitt_direction_missing"
        elif discharge:
            rates = re.findall(r"(?<![\d.])0\.[15]c\b", path.rsplit("/", 1)[-1].lower())
            if len(set(rates)) != 1:
                continue
            kind = rates[0]
        else:
            continue
        results.setdefault((experiment, cell), {}).setdefault(kind, []).append(path)
    return results, faulty


def main():
    reader = runpy.run_path(str(PARENT))
    emit, fetch = reader["emit"], reader["fetch"]
    start, total, _, tail = fetch("bytes=-65557", 4 << 20)
    if total != 850389987 or hashlib.sha256(tail).hexdigest() != TAIL_HASH:
        raise ValueError("I-0030 archive length or tail hash mismatch")
    offset, other_total, _, directory = fetch("bytes=850155640-850389964", (4 << 20) - len(tail))
    if other_total != total or hashlib.sha256(directory).hexdigest() != DIRECTORY_HASH:
        raise ValueError("I-0030 archive length or directory hash mismatch")
    overlap = offset + len(directory) - start
    if overlap <= 0 or directory[-overlap:] != tail[:overlap]:
        raise ValueError("Catalogue overlaps disagree")
    names = list(reader["paths"](directory))
    if len(names) != 1056 or sum("rpt" in name.lower() and name.lower().endswith(".csv") for name in names) != 865:
        raise ValueError("Directory counts differ from I-0030")
    results, faulty = group(names)
    emit(overlap_bytes=overlap, count=len(names), faulty_paths=faulty)
    for (experiment, cell), files in sorted(results.items()):
        emit(experiment=experiment, cell=cell, files=files,
             unambiguous_pair=all(len(files.get(rate, [])) == 1 for rate in ("0.1c", "0.5c")),
             gitt_direction_explicit="gitt_discharge" in files)


if __name__ == "__main__":
    main()
