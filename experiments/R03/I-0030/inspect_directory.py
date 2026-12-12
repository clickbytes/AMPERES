"""List a versioned Zenodo ZIP directory without reading any file entries."""

import hashlib
import json
import re
import struct
import sys
from urllib.request import Request, urlopen


URL = "https://zenodo.org/records/7235858/files/Battery%20Degradation%20Data.zip"
TAIL = 65557
LIMIT = 4 << 20
EOCD = struct.Struct("<4s4H2LH")
ENTRY = struct.Struct("<4s6H3L5H2L")


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def fetch(specification, budget):
    emit(request=specification)
    request = Request(URL, headers={"Range": specification, "Accept-Encoding": "identity"})
    with urlopen(request, timeout=30) as response:
        etag = response.headers.get("ETag")
        modified = response.headers.get("Last-Modified")
        content_range = response.headers.get("Content-Range", "")
        emit(url=response.geturl(), status=response.status, content_range=content_range,
             etag=etag, last_modified=modified)
        match = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", content_range)
        if response.status != 206 or not match:
            raise ValueError("Expected HTTP 206 with a numeric Content-Range")
        if response.headers.get("Content-Encoding", "identity") != "identity":
            raise ValueError("Expected identity encoding")
        start, end, total = map(int, match.groups())
        expected = (max(0, total - TAIL), total - 1) if specification == f"bytes=-{TAIL}" else tuple(
            map(int, specification.removeprefix("bytes=").split("-"))
        )
        size = end - start + 1
        if (start, end) != expected or not 0 <= start <= end < total or not 0 < size <= budget:
            raise ValueError("Mismatched or excessive byte range")
        if int(response.headers.get("Content-Length", "-1")) != size:
            raise ValueError("Content-Length does not match the byte range")
        body = response.read(size)
        emit(body_bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        if len(body) != size:
            raise ValueError("Short read")
        return start, total, (etag, modified), body


def parse_end(tail, absolute_start):
    for pos in range(len(tail) - EOCD.size, -1, -1):
        if tail[pos:pos + 4] != b"PK\x05\x06":
            continue
        _, disk, directory_disk, local_count, count, size, offset, comment = EOCD.unpack_from(tail, pos)
        if pos + EOCD.size + comment != len(tail):
            continue
        if disk or directory_disk or local_count != count or count == 0xffff:
            raise ValueError("Multipart or ZIP64 archive")
        if size in (0, 0xffffffff) or offset + size != absolute_start + pos:
            raise ValueError("Directory does not end at the standard EOCD")
        return count, size, offset
    raise ValueError("No complete standard EOCD found")


def paths(directory):
    cursor = 0
    while cursor < len(directory):
        fields = ENTRY.unpack_from(directory, cursor)
        if fields[0] != b"PK\x01\x02":
            raise ValueError("Invalid central entry signature")
        name_length, extra_length, comment_length, disk = fields[10:14]
        start = cursor + ENTRY.size
        cursor = start + name_length + extra_length + comment_length
        if not name_length or cursor > len(directory) or disk:
            raise ValueError("Invalid central entry extent or disk")
        encoding = "utf-8" if fields[3] & 0x800 else "cp437"
        yield directory[start:start + name_length].decode(encoding)


def main():
    emit(python=sys.version.split()[0], budget_bytes=LIMIT)
    start, total, validators, tail = fetch(f"bytes=-{TAIL}", LIMIT)
    expected_count, size, offset = parse_end(tail, start)
    if offset >= start:
        directory = tail[offset - start:offset - start + size]
    else:
        if size > LIMIT - len(tail):
            raise ValueError("Directory exceeds remaining transfer budget")
        _, other_total, other_validators, directory = fetch(
            f"bytes={offset}-{offset + size - 1}", LIMIT - len(tail)
        )
        if other_total != total or other_validators != validators:
            raise ValueError("Archive length or validators changed between responses")
    names = list(paths(directory))
    if len(names) != expected_count:
        raise ValueError(f"Expected {expected_count} entries, found {len(names)}")
    candidates = sorted(name for name in names if name.lower().endswith(".csv") and "rpt" in name.lower())
    etag, _ = validators
    emit(count=len(names), directory_size=size, directory_offset=offset,
         strong_etag=bool(etag and not etag.startswith("W/")), rpt_csv_count=len(candidates),
         sample_paths=candidates[:12], directory_sha256=hashlib.sha256(directory).hexdigest())


if __name__ == "__main__":
    main()
