"""List NASA archive paths via bounded ranges without logging signed URLs."""

import hashlib
import re
import runpy
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


ROOT = Path(__file__).resolve().parents[1]
URL = "https://data.nasa.gov/docs/legacy/ames/5.RW_Skewed_High_Room_Temp_DataSet_2Post.zip"
HOST = "data-nasa-bucket-production.s3.us-east-1.amazonaws.com"
TOTAL = 89847431
ETAG = '"9a0fabc687ae3a8d990c9d6f2f0412d4"'
TAIL = 65557
BUDGET = 4 << 20


class NASAFileRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        destination = urlsplit(newurl)
        if (urlsplit(req.full_url).hostname != "data.nasa.gov"
                or destination.hostname != HOST or destination.scheme != "https"
                or destination.username is not None):
            raise ValueError("Unexpected ZIP redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(first, end, allowance, emit):
    size = end - first + 1
    if not 0 <= first <= end < TOTAL or size > allowance:
        raise ValueError("Range exceeds archive or byte budget")
    specification = f"bytes={first}-{end}"
    emit(request=specification)
    request = Request(URL, headers={"Range": specification, "Accept-Encoding": "identity"})
    try:
        with build_opener(NASAFileRedirect()).open(request, timeout=15) as response:
            host = urlsplit(response.geturl()).hostname
            content_range = response.headers.get("Content-Range", "")
            etag = response.headers.get("ETag")
            emit(status=response.status, effective_host=host, content_range=content_range, etag=etag)
            if (response.status != 206 or host != HOST or etag != ETAG
                    or content_range != f"bytes {first}-{end}/{TOTAL}"
                    or response.headers.get("Content-Encoding", "identity") != "identity"
                    or response.headers.get("Content-Length") != str(size)):
                raise ValueError("Response does not match the pinned byte range")
            data = response.read(size)
    except HTTPError as exc:
        raise ValueError(f"Archive HTTP status {exc.code}") from None
    except (TimeoutError, URLError, OSError) as exc:
        raise ValueError(f"Archive transport failed: {type(exc).__name__}") from None
    emit(body_bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    if len(data) != size:
        raise ValueError("Short archive read")
    return data


def main():
    parser = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    emit = parser["emit"]
    emit(python=sys.version.split()[0], budget_bytes=BUDGET)
    start = TOTAL - TAIL
    tail = fetch(start, TOTAL - 1, BUDGET, emit)
    entries, size, offset = parser["parse_end"](tail, start)
    if offset >= start:
        directory = tail[offset-start:offset-start+size]
    else:
        directory = fetch(offset, offset + size - 1, BUDGET - len(tail), emit)
        overlap = offset + size - start
        if overlap > 0 and directory[-overlap:] != tail[:overlap]:
            raise ValueError("Repeated directory bytes disagree")
    names = list(parser["paths"](directory))
    if len(names) != entries:
        raise ValueError("Directory record count mismatch")
    subjects = sorted({match.group().upper() for name in names for match in re.finditer(r"RW(?:17|18|19|20)(?!\d)", name, re.I)})
    documents = [name for name in names if name.lower().endswith((".txt", ".pdf", ".doc", ".docx", ".md"))]
    emit(entries=entries, directory_size=size, directory_offset=offset,
         directory_sha256=hashlib.sha256(directory).hexdigest(),
         subject_labels=subjects, document_paths=documents, paths=names)


if __name__ == "__main__":
    main()
