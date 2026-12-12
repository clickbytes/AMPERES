"""Use one verified public NASA catalogue for all three I-0051 specimens."""

import hashlib
import io
from pathlib import Path
import runpy
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener
import zipfile


ROOT = Path(__file__).resolve().parents[1]


def main():
    nasa = runpy.run_path(str(ROOT / "I-0045" / "nasa_directory.py"))
    transport = runpy.run_path(str(ROOT / "I-0049" / "retry.py"))
    parser = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    inflater = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))
    forecast = runpy.run_path(str(ROOT / "I-0051" / "predict_duration.py"))
    emit = parser["emit"]
    total = nasa["TOTAL"]
    remaining = 96 << 20
    address = None

    def get(first, end):
        nonlocal remaining, address
        size = end - first + 1
        if not 0 <= first <= end < total or size > remaining:
            raise ValueError("Invalid NASA range or byte budget")
        requested = f"bytes={first}-{end}"
        emit(request=requested)
        req = Request(address or nasa["URL"], headers={"Range": requested, "Accept-Encoding": "identity"})
        opener = build_opener(transport["NoRedirect"]() if address else nasa["NASAFileRedirect"]())
        try:
            with opener.open(req, timeout=30) as reply:
                target = urlsplit(reply.geturl())
                range_header = reply.headers.get("Content-Range")
                etag = reply.headers.get("ETag")
                emit(status=reply.status, effective_host=target.hostname,
                     etag=etag, content_range=range_header)
                if (target.scheme != "https" or target.hostname != nasa["HOST"] or reply.status != 206
                        or range_header != f"bytes {first}-{end}/{total}" or etag != nasa["ETAG"]
                        or reply.headers.get("Content-Length") != str(size)
                        or reply.headers.get("Content-Encoding", "identity") != "identity"):
                    raise ValueError("Response contradicts pinned archive metadata")
                address = reply.geturl()
                body = reply.read(size)
        except HTTPError as exc:
            raise ValueError(f"Archive HTTP status {exc.code}") from None
        except (URLError, OSError) as exc:
            raise ValueError(f"Archive transport failed: {type(exc).__name__}") from None
        remaining -= len(body)
        emit(body_bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        if len(body) != size:
            raise ValueError("Short archive range")
        return body

    emit(python=nasa["sys"].version.split()[0], numpy=forecast["np"].__version__,
         scipy=runpy.run_path(str(ROOT / "I-0048" / "check_trace.py"))["scipy"].__version__)
    start = total - 22
    tail = get(start, total - 1)
    count, size, offset = parser["parse_end"](tail, start)
    directory = get(offset, offset + size - 1)
    if (hashlib.sha256(tail).hexdigest() != "3e5799d08b02868d65e768dae5b44310420b9bde1898322c4ac1159d1c261bf9"
            or hashlib.sha256(directory).hexdigest() != "3a47ab1aab227402ae326e7796c56471bcad3a27a28908cf711a1428da4771dc"):
        raise ValueError("NASA directory differs from I-0046")
    virtual = directory + parser["EOCD"].pack(b"PK\x05\x06", 0, 0, count, count, size, 0, 0)
    with zipfile.ZipFile(io.BytesIO(virtual)) as catalogue:
        entries = catalogue.infolist()
    decode = inflater["decode"]
    decode.__globals__["MAX_OUTPUT"] = 128 << 20
    local = inflater["LOCAL"]

    def read(cell, on_member):
        path = f"RW_Skewed_High_Room_Temp_DataSet_2Post/data/Matlab/{cell}.mat"
        info, = [entry for entry in entries if entry.filename == path]
        member_budget = remaining
        first = info.header_offset
        header = get(first, first + local.size - 1)
        name_size, extra_size = local.unpack(header)[-2:]
        payload_start = first + local.size
        payload_end = payload_start + name_size + extra_size + info.compress_size - 1
        if (not payload_start <= payload_end < offset or info.file_size > 128 << 20
                or member_budget - remaining + payload_end - payload_start + 1 > 32 << 20):
            raise ValueError("Invalid measurement member bounds")
        payload = get(payload_start, payload_end)
        data = decode(info, header, payload)
        emit(member=path, decoded_bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        emit(**on_member(data, cell))

    runner = forecast["main"]
    runner.__globals__["read"] = read
    runner()


if __name__ == "__main__":
    main()
