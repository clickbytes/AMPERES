"""Read a single NASA documentation member without saving it."""

import hashlib
import io
from pathlib import Path
import re
import runpy
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
BUDGET = 128 << 10
DOC_CAP = 256 << 10
FILENAME = "RW_Skewed_High_Room_Temp_DataSet_2Post/README_RW_SkewedHigh_RT.Rmd"
KEYWORDS = re.compile(r"power|curren|voltage|time|temperatur|licen[cs]|copyright|RW(?:17|18|19|20)", re.I)


def main():
    nasa = runpy.run_path(str(ROOT / "I-0045" / "nasa_directory.py"))
    parser = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    intake = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))
    emit = parser["emit"]
    remaining = BUDGET

    def get(first, end):
        nonlocal remaining
        data = nasa["fetch"](first, end, remaining, emit)
        remaining -= len(data)
        return data

    emit(python=sys.version.split()[0], budget_bytes=BUDGET)
    start = nasa["TOTAL"] - 22
    end = get(start, nasa["TOTAL"] - 1)
    count, size, offset = parser["parse_end"](end, start)
    directory = get(offset, offset + size - 1)
    if hashlib.sha256(end).hexdigest() != "3e5799d08b02868d65e768dae5b44310420b9bde1898322c4ac1159d1c261bf9":
        raise ValueError("ZIP end hash differs from I-0046")
    if hashlib.sha256(directory).hexdigest() != "3a47ab1aab227402ae326e7796c56471bcad3a27a28908cf711a1428da4771dc":
        raise ValueError("ZIP directory hash differs from I-0046")
    virtual = directory + parser["EOCD"].pack(b"PK\x05\x06", 0, 0, count, count, len(directory), 0, 0)
    with zipfile.ZipFile(io.BytesIO(virtual)) as catalogue:
        info, = [entry for entry in catalogue.infolist() if entry.filename == FILENAME]
    if info.file_size > DOC_CAP:
        raise ValueError("Documentation inflation size exceeds cap")
    first = info.header_offset
    local = intake["LOCAL"]
    header = get(first, first + local.size - 1)
    name_len, extra_len = local.unpack(header)[-2:]
    payload_start = first + local.size
    payload_end = payload_start + name_len + extra_len + info.compress_size - 1
    if not 0 <= first < payload_start <= payload_end < offset:
        raise ValueError("Invalid local ZIP range")
    payload = get(payload_start, payload_end)
    data = intake["decode"](info, header, payload)
    lines = data.decode("utf-8-sig").splitlines()
    selected = [(i, s) for i, s in enumerate(lines, 1) if KEYWORDS.search(s)]
    emit(path=FILENAME, decoded_bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
         lines=len(lines), keyword_lines=[i for i, _ in selected])
    if sys.argv[1:] == ["--display"]:
        for i, line in selected:
            print(f"{i}: {line}")


if __name__ == "__main__":
    main()
