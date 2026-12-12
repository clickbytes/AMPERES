"""Verify the licensed repository artifact and inventory ZIP paths only."""

import collections
import hashlib
import io
import json
from pathlib import PurePosixPath
import sys
from urllib.parse import urlsplit
from urllib.request import urlopen
import zipfile


URL = ("https://data.mendeley.com/public-files/datasets/ptxpzt876r/files/"
       "8f031ea1-69f8-499c-b219-36d9ac9f0606/file_downloaded")
SIZE = 10418366
SHA = "8922a6f25ccd6d422e2c476dc5aaf3b8b4e98bee6cbb482d2432b1c00e812fa4"


def emit(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def verified_archive():
    emit(python=sys.version.split()[0], budget_bytes=SIZE + 1)
    with urlopen(URL, timeout=15) as response:
        final = urlsplit(response.geturl())
        emit(status=response.status, effective_host=final.hostname)
        if final.scheme != "https" or response.status != 200:
            raise ValueError("Unexpected repository download response")
        raw = response.read(SIZE + 1)
    digest = hashlib.sha256(raw).hexdigest()
    emit(downloaded_bytes=len(raw), sha256=digest)
    if len(raw) != SIZE or digest != SHA:
        raise ValueError("Published archive size or hash differs from the download")
    return zipfile.ZipFile(io.BytesIO(raw))


def main():
    with verified_archive() as archive:
        files = [entry for entry in archive.infolist() if not entry.is_dir()]
        suffixes = collections.Counter(PurePosixPath(e.filename).suffix.lower() for e in files)
        paths = {e.filename for e in files}
        if len(paths) != len(files) or sum(suffixes.values()) != len(files):
            raise ValueError("Duplicate or miscounted archive paths")
        for path in paths:
            posix = PurePosixPath(path)
            if not posix.parts or posix.is_absolute() or ".." in posix.parts or "\\" in path:
                raise ValueError("Ambiguous archive path")
        roots = collections.Counter(PurePosixPath(e.filename).parts[0] for e in files)
        emit(file_count=len(files), suffixes=suffixes, roots=roots,
             compressed_total=sum(e.compress_size for e in files),
             uncompressed_total=sum(e.file_size for e in files))
        for entry in files:
            emit(path=entry.filename, compressed_size=entry.compress_size, size=entry.file_size)


if __name__ == "__main__":
    main()
