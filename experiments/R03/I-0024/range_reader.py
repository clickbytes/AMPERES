"""Draft seekable HTTP byte source for a single, serial decoder.

All limits are per instance. max_bytes caps response payload consumed by
the reader, excluding protocol overhead. max_requests includes retries.
max_read limits one logical read. Cache entries are successful requested
ranges, with no prefetch. Audit offsets are zero-based, end inclusive.
If the server supplies no validators, byte hashes only identify the ranges
actually observed. They do not establish whole-object version identity.
"""

from collections import OrderedDict
from hashlib import sha256
from http.client import HTTPException, IncompleteRead
import io
import math
import operator
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class BudgetError(OSError):
    """A read would exceed a configured bound."""


class RangeError(OSError):
    """The requested range could not be verified."""


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise HTTPError(req.full_url, code, "Redirect refused", headers, fp)


def _header(headers, name):
    values = headers.get_all(name, []) if hasattr(headers, "get_all") else [
        v for k, v in headers.items() if k.lower() == name.lower()
    ]
    if len(values) > 1:
        raise RangeError("Duplicate " + name)
    return values[0] if values else None


class RangeReader(io.RawIOBase):
    """Use a pinned length and optional literal ETag / Last-Modified values.

    An injected opener must provide open(request, timeout=...) and must not
    redirect or retry internally. Use one reader per serial seek/read stream.
    """

    def __init__(self, url, *, length, max_bytes, max_requests, max_read=8 << 20,
                 max_range=1 << 20, cache_bytes=8 << 20, etag=None,
                 last_modified=None, timeout=30, opener=None):
        super().__init__()
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
            raise ValueError("Expected HTTP(S) URL without userinfo")
        for value in (length, max_bytes, max_requests, max_read, max_range, cache_bytes):
            if type(value) is not int or value < 0:
                raise ValueError("Length and budgets must be nonnegative integers")
        if not 0 < max_range <= max_read:
            raise ValueError("Require 0 < max_range <= max_read")
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Expected finite positive timeout")
        self._url = url
        self._opener = build_opener(_NoRedirect()) if opener is None else opener
        self.length = length
        self.max_bytes = max_bytes
        self.max_requests = max_requests
        self.max_read = max_read
        self.max_range = max_range
        self._cache_limit = cache_bytes
        self._cache = OrderedDict()
        self._cached = self._pos = 0
        self._timeout = timeout
        self._validators = {"ETag": etag, "Last-Modified": last_modified}
        self.requests = self.bytes_read = self.cache_hits = 0
        self.audit = []

    def readable(self):
        self._checkClosed()
        return True

    def seekable(self):
        self._checkClosed()
        return True

    def tell(self):
        self._checkClosed()
        return self._pos

    def seek(self, offset, whence=io.SEEK_SET):
        self._checkClosed()
        bases = {io.SEEK_SET: 0, io.SEEK_CUR: self._pos, io.SEEK_END: self.length}
        whence = operator.index(whence)
        if whence not in bases:
            raise ValueError("Invalid seek origin")
        pos = bases[whence] + operator.index(offset)
        if pos < 0:
            raise ValueError("Negative seek position")
        self._pos = pos
        return pos

    def _verify(self, response, start, end, entry):
        headers = response.headers
        entry["status"] = response.status
        entry["content_range"] = _header(headers, "Content-Range")
        if response.status != 206:
            raise RangeError("Expected HTTP 206")
        if entry["content_range"] != f"bytes {start}-{end}/{self.length}":
            raise RangeError("Content-Range mismatch")
        size = _header(headers, "Content-Length")
        if size is not None and size != str(end + 1 - start):
            raise RangeError("Content-Length mismatch")
        if (_header(headers, "Content-Encoding") or "identity").lower() != "identity":
            raise RangeError("Encoded representation")
        observed = {name: _header(headers, name) for name in self._validators}
        entry.update(observed)
        for name, pinned in self._validators.items():
            if pinned is not None and observed[name] != pinned:
                raise RangeError("Changed or missing " + name)
        self._validators = observed

    def _fetch(self, start, stop):
        """At most two attempts total, retaining only a verified prefix."""
        received = bytearray()
        for attempt in (1, 2):
            first = start + len(received)
            count = stop - first
            if self.requests >= self.max_requests or count > self.max_bytes - self.bytes_read:
                raise BudgetError("Insufficient HTTP request or payload budget")
            headers = {"Range": f"bytes={first}-{stop-1}", "Accept-Encoding": "identity"}
            request = Request(self._url, headers=headers)
            self.requests += 1
            entry = dict(request=self.requests, attempt=attempt, start=first, end=stop-1,
                         status=None, bytes=0, sha256=None)
            self.audit.append(entry)
            try:
                with self._opener.open(request, timeout=self._timeout) as response:
                    self._verify(response, first, stop-1, entry)
                    try:
                        chunk = response.read(count)
                    except IncompleteRead as exc:
                        chunk = exc.partial
                    except (OSError, HTTPException):
                        # The stream may have consumed an unknown prefix.
                        self.bytes_read += count
                        entry["reserved_unknown_bytes"] = count
                        raise
                    if len(chunk) > count:
                        raise RangeError("Opener exceeded bounded read")
                    self.bytes_read += len(chunk)
                    entry.update(bytes=len(chunk), sha256=sha256(chunk).hexdigest())
                    received.extend(chunk)
                if len(received) == stop - start:
                    entry["range_sha256"] = sha256(received).hexdigest()
                    return bytes(received)
                entry["error"] = "short_read"
            except HTTPError as exc:
                entry.update(status=exc.code, error="HTTPError")
                exc.close()
            except (OSError, HTTPException) as exc:
                entry["error"] = str(exc) if isinstance(exc, RangeError) else type(exc).__name__
        raise RangeError(f"Unable to verify bytes {start}-{stop-1} after two attempts")

    def _piece(self, pos, stop):
        next_start = min(stop, pos + self.max_range)
        for start, data in self._cache.items():
            if start <= pos < start + len(data):
                self._cache.move_to_end(start)
                self.cache_hits += 1
                return data[pos-start:stop-start]
            if pos < start < next_start:
                next_start = start
        data = self._fetch(pos, next_start)
        if len(data) <= self._cache_limit:
            while self._cached + len(data) > self._cache_limit or len(self._cache) >= 1024:
                self._cached -= len(self._cache.popitem(last=False)[1])
            self._cache[pos] = data
            self._cached += len(data)
        return data

    def read(self, size=-1):
        self._checkClosed()
        n = -1 if size is None else operator.index(size)
        remaining = max(0, self.length - self._pos)
        n = remaining if n < 0 else min(remaining, n)
        if n > self.max_read:
            raise BudgetError("Logical read exceeds allocation limit")
        output = bytearray()
        stop = self._pos + n
        while len(output) < n:
            output.extend(self._piece(self._pos + len(output), stop))
        self._pos = stop
        return bytes(output)

    def readall(self):
        # RawIOBase's default loops over short reads, bypassing max_read.
        return self.read()

    def readinto(self, buffer):
        view = memoryview(buffer).cast("B")
        if view.readonly:
            raise TypeError("readinto requires writable memory")
        data = self.read(len(view))
        view[:len(data)] = data
        return len(data)

    def close(self):
        if hasattr(self, "_cache"):
            self._cache.clear()
            self._cached = 0
        super().close()
