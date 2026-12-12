"""Verify and inspect the two preselected cycler exports."""

import csv
import hashlib
import io
import json
import math
import runpy
import struct
import sys
import zipfile
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUDGET = 16 << 20
MAX_OUTPUT = 32 << 20
LOCAL = struct.Struct("<4s5H3L2H")
TOTAL = 850389987


def decode(info, header, payload):
    signature, _, flags, method, _, _, crc, packed, unpacked, name_len, extra_len = LOCAL.unpack(header)
    if signature != b"PK\x03\x04" or flags != info.flag_bits or flags & ~0x80e:
        raise ValueError("Invalid local ZIP header or unsupported flags")
    if method != info.compress_type or name_len + extra_len + info.compress_size != len(payload):
        raise ValueError("ZIP method or local payload differs from the directory")
    if not flags & 8 and (crc, packed, unpacked) != (info.CRC, info.compress_size, info.file_size):
        raise ValueError("Local ZIP sizes or CRC differ from the directory")
    encoding = "utf-8" if flags & 0x800 else "cp437"
    if payload[:name_len].decode(encoding) != info.orig_filename:
        raise ValueError("Local filename differs from the pinned directory")
    if info.file_size > MAX_OUTPUT:
        raise ValueError("Unpacked entry exceeds byte limit")
    packed_data = payload[name_len + extra_len:]
    if method == zipfile.ZIP_STORED:
        result = packed_data
    elif method == zipfile.ZIP_DEFLATED:
        inflater = zlib.decompressobj(-15)
        result = inflater.decompress(packed_data, MAX_OUTPUT + 1)
        if not inflater.eof or inflater.unused_data or inflater.unconsumed_tail:
            raise ValueError("Incomplete, oversized or trailing deflate stream")
    else:
        raise ValueError("Unsupported compression")
    if len(result) != info.file_size or zlib.crc32(result) != info.CRC:
        raise ValueError("Unpacked ZIP length or CRC mismatch")
    return result


def summarize(data):
    text = data.decode("utf-8-sig")
    records = csv.reader(io.StringIO(text, newline=""), strict=True)
    header = next(records)
    indices = {}
    for channel, names in {
        "time": ("time", "t"),
        "voltage": ("voltage", "ewe"),
        "current": ("current", "i", "<i>"),
        "temperature": ("temperature", "temp"),
    }.items():
        hits = [i for i, label in enumerate(header)
                if label.strip().lower().split("/")[0].split("(")[0].split("[")[0].strip() in names]
        if len(hits) == 1:
            indices[channel] = hits[0]
    if not {"time", "voltage", "current"} <= indices.keys():
        raise ValueError(f"Missing unique required columns: {header!r}")
    values = {key: [] for key in indices}
    bad = dict.fromkeys(indices, 0)
    rows = 0
    for row in records:
        rows += 1
        if len(row) != len(header):
            raise ValueError(f"Malformed CSV row {rows + 1}")
        for key, index in indices.items():
            try:
                number = float(row[index])
                if not math.isfinite(number):
                    raise ValueError
                values[key].append(number)
            except ValueError:
                bad[key] += 1
    times = values["time"]
    decreasing = sum(a > b for a, b in zip(times, times[1:]))
    duplicates = len(times) - len(set(times))
    # Independent plain-line reconstruction. Refuse quoting because a delimiter
    # inside a quoted field would invalidate this comparison method.
    lines = text.splitlines()
    if any('"' in line for line in lines):
        raise ValueError("Independent plain-line checker requires unquoted fields")
    time_column = indices["time"]
    plain = []
    for line in lines[1:]:
        try:
            value = float(line.split(",")[time_column])
            if math.isfinite(value):
                plain.append(value)
        except (ValueError, IndexError):
            continue
    if (len(lines) - 1, len(plain), sum(b < a for a, b in zip(plain, plain[1:]))) != (
        rows, len(times), decreasing
    ):
        raise ValueError("Independent row or time-order check disagrees")
    return dict(header=header, channel_headers={key: header[i] for key, i in indices.items()},
                rows=rows, invalid=bad, duplicates=duplicates, decreasing=decreasing,
                elapsed=times[-1] - times[0] if times else None,
                extrema={key: [min(series), max(series)] for key, series in values.items() if series})


def main():
    reader = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    prior = runpy.run_path(str(ROOT / "I-0031" / "match_directory.py"))
    emit = reader["emit"]
    remaining = BUDGET

    def get(specification):
        nonlocal remaining
        offset, total, _, body = reader["fetch"](specification, remaining)
        if total != TOTAL:
            raise ValueError("Archive length mismatch")
        remaining -= len(body)
        return offset, body

    emit(python=sys.version.split()[0], budget_bytes=BUDGET)
    start, tail = get("bytes=-65557")
    offset, directory = get("bytes=850155640-850389964")
    overlap = offset + len(directory) - start
    if (hashlib.sha256(tail).hexdigest() != prior["TAIL_HASH"]
            or hashlib.sha256(directory).hexdigest() != prior["DIRECTORY_HASH"]
            or overlap != 65535 or directory[-overlap:] != tail[:overlap]):
        raise ValueError("Archive metadata differs from I-0031")
    count = len(list(reader["paths"](directory)))
    # Rebase the EOCD for zipfile to read the directory as a local, zero-origin
    # stream, while preserving member offsets stored in the entries themselves.
    virtual = directory + reader["EOCD"].pack(b"PK\x05\x06", 0, 0, count, count, len(directory), 0, 0)
    with zipfile.ZipFile(io.BytesIO(virtual)) as catalogue:
        grouped, _ = prior["group"](catalogue.namelist())
        selection = grouped[(1, "D")]
        for rate in ("0.1c", "0.5c"):
            path, = selection[rate]
            info, = [entry for entry in catalogue.infolist() if entry.filename == path]
            first = info.header_offset
            _, header = get(f"bytes={first}-{first + LOCAL.size - 1}")
            name_len, extra_len = LOCAL.unpack(header)[-2:]
            payload_start = first + LOCAL.size
            payload_end = payload_start + name_len + extra_len + info.compress_size - 1
            if not 0 <= first < payload_start <= payload_end < offset:
                raise ValueError("Invalid local entry range")
            _, payload = get(f"bytes={payload_start}-{payload_end}")
            result = decode(info, header, payload)
            emit(path=path, sha256=hashlib.sha256(result).hexdigest(), bytes=len(result))
            emit(path=path, **summarize(result))


if __name__ == "__main__":
    main()
