"""Use one public redirect, then reuse the pinned NASA download in memory."""

import hashlib
import io
from pathlib import Path
import runpy
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import zipfile

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    nasa = runpy.run_path(str(ROOT / "I-0045" / "nasa_directory.py"))
    parser = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    decoder = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))
    model = runpy.run_path(str(ROOT / "I-0048" / "check_trace.py"))
    emit = parser["emit"]
    emit(python=nasa["sys"].version.split()[0], numpy=np.__version__, scipy=model["scipy"].__version__)
    axis = np.array([0., 1.])
    trap, product = model["integrate"](axis, axis + 1, axis + 1)
    if trap != 2.5 or abs(product - 7 / 3) > 1e-12:
        raise ValueError("Synthetic integration check failed")
    remaining = 32 << 20
    address = None

    def get(first, end):
        nonlocal address, remaining
        size = end - first + 1
        total = nasa["TOTAL"]
        if not 0 <= first <= end < total or size > remaining:
            raise ValueError("Invalid NASA range or byte budget")
        spec = f"bytes={first}-{end}"
        emit(request=spec)
        req = Request(address or nasa["URL"], headers={"Range": spec, "Accept-Encoding": "identity"})
        opener = build_opener(NoRedirect() if address else nasa["NASAFileRedirect"]())
        try:
            with opener.open(req, timeout=20) as response:
                target = urlsplit(response.geturl())
                etag = response.headers.get("ETag")
                actual_range = response.headers.get("Content-Range")
                emit(status=response.status, effective_host=target.hostname,
                     etag=etag, content_range=actual_range)
                if (target.scheme != "https" or target.hostname != nasa["HOST"] or response.status != 206
                        or actual_range != f"bytes {first}-{end}/{total}" or etag != nasa["ETAG"]
                        or response.headers.get("Content-Length") != str(size)
                        or response.headers.get("Content-Encoding", "identity") != "identity"):
                    raise ValueError("Response contradicts pinned archive metadata")
                address = response.geturl()
                body = response.read(size)
        except HTTPError as exc:
            raise ValueError(f"Archive HTTP status {exc.code}") from None
        except (URLError, OSError) as exc:
            raise ValueError(f"Archive transport failed: {type(exc).__name__}") from None
        remaining -= len(body)
        emit(body_bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        if len(body) != size:
            raise ValueError("Short archive range")
        return body

    start = nasa["TOTAL"] - 22
    end = get(start, nasa["TOTAL"] - 1)
    count, size, offset = parser["parse_end"](end, start)
    directory = get(offset, offset + size - 1)
    if (hashlib.sha256(end).hexdigest() != "3e5799d08b02868d65e768dae5b44310420b9bde1898322c4ac1159d1c261bf9"
            or hashlib.sha256(directory).hexdigest() != "3a47ab1aab227402ae326e7796c56471bcad3a27a28908cf711a1428da4771dc"):
        raise ValueError("NASA directory differs from I-0046")
    virtual = directory + parser["EOCD"].pack(b"PK\x05\x06", 0, 0, count, count, size, 0, 0)
    with zipfile.ZipFile(io.BytesIO(virtual)) as catalogue:
        info, = [e for e in catalogue.infolist() if e.filename == model["NAME"]]
    local = decoder["LOCAL"]
    begin = info.header_offset
    header = get(begin, begin + local.size - 1)
    name_size, extra_size = local.unpack(header)[-2:]
    first = begin + local.size
    final = first + name_size + extra_size + info.compress_size - 1
    if not first <= final < offset or info.file_size > 128 << 20:
        raise ValueError("Invalid measurement member size or offsets")
    payload = get(first, final)
    decode = decoder["decode"]
    decode.__globals__["MAX_OUTPUT"] = 128 << 20
    data = decode(info, header, payload)
    emit(member=info.filename, decoded_bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    emit(**model["summarize"](data))


if __name__ == "__main__":
    main()
