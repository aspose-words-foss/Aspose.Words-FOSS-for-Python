"""Deflate / inflate engines of the port's ``ZlibCodec`` on Python's built-in ``zlib`` (C)."""
from __future__ import annotations

import zlib

Z_OK = 0
Z_STREAM_END = 1
Z_DATA_ERROR = -3
Z_BUF_ERROR = -5

# FlushType of the port: None_ 0, Partial 1, Sync 2, Full 3, Finish 4.
_FLUSH_FINISH = 4
_ZLIB_FLUSH = {1: getattr(zlib, "Z_PARTIAL_FLUSH", zlib.Z_SYNC_FLUSH), 2: zlib.Z_SYNC_FLUSH, 3: zlib.Z_FULL_FLUSH}

_MEM_LEVEL = 8


def _wbits(window_bits: int, header: bool) -> int:
    return window_bits if header else -window_bits


class Unsupported(Exception):
    """Parameters zlib does not take."""


def _int(value) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


class NativeInflate:
    """``InflateManager`` replacement."""

    def __init__(self, codec, window_bits: int, expect_header: bool) -> None:
        bits = _int(window_bits)
        if bits is None or not 8 <= bits <= 15 or not isinstance(expect_header, bool):
            raise Unsupported(f"inflate window bits {window_bits!r}")
        try:
            # zlib's maximum window inflates any stream (zlib rejects a raw window of 8 that InflateManager accepts).
            d = zlib.decompressobj(_wbits(zlib.MAX_WBITS, expect_header))
        except (ValueError, zlib.error) as e:
            raise Unsupported(str(e)) from e
        self._codec = codec
        self._d = d
        codec.total_bytes_in = 0
        codec.total_bytes_out = 0
        codec.message = None

    def inflate(self, flush) -> int:
        z = self._codec
        d = self._d
        if d.eof:
            return Z_STREAM_END
        n_in = z.available_bytes_in
        n_out = z.available_bytes_out
        if n_out <= 0:
            return Z_BUF_ERROR
        data = bytes(z.input_buffer[z.next_in:z.next_in + n_in]) if n_in > 0 else b""
        try:
            out = d.decompress(data, n_out)
        except zlib.error as e:
            z.message = str(e)
            return Z_DATA_ERROR
        consumed = n_in - len(d.unconsumed_tail) - (len(d.unused_data) if d.eof else 0)
        if consumed:
            z.next_in += consumed
            z.available_bytes_in -= consumed
            z.total_bytes_in += consumed
        n = len(out)
        if n:
            z.output_buffer[z.next_out:z.next_out + n] = out
            z.next_out += n
            z.available_bytes_out -= n
            z.total_bytes_out += n
        if d.eof:
            return Z_STREAM_END
        return Z_OK if (consumed or n) else Z_BUF_ERROR

    def end(self) -> int:
        self._d = None
        return Z_OK


class NativeDeflate:
    """``DeflateManager`` replacement."""

    def __init__(self, codec, level: int, window_bits: int, strategy: int, want_header: bool) -> None:
        lv, bits, st = _int(level), _int(window_bits), _int(strategy)
        if (lv is None or not 0 <= lv <= 9 or bits is None or not 9 <= bits <= 15 or st not in (0, 1, 2)
                or not isinstance(want_header, bool)):
            raise Unsupported(f"deflate level {level!r}, window bits {window_bits!r}, strategy {strategy!r}")
        try:
            c = zlib.compressobj(lv, zlib.DEFLATED, _wbits(bits, want_header), _MEM_LEVEL, st)
        except (ValueError, zlib.error) as e:
            raise Unsupported(str(e)) from e
        self._codec = codec
        self.want_rfc_1950_header_bytes = want_header
        self._c = c
        codec.total_bytes_in = 0
        codec.total_bytes_out = 0
        codec.message = None
        codec._Adler32 = 1
        self._pending = b""
        self._pos = 0
        self._finished = False

    def deflate(self, flush) -> int:
        z = self._codec
        flush = int(flush)
        n_in = z.available_bytes_in
        if n_in > 0 and not self._finished:
            chunk = self._c.compress(bytes(z.input_buffer[z.next_in:z.next_in + n_in]))
            z.next_in += n_in
            z.available_bytes_in = 0
            z.total_bytes_in += n_in
            if chunk:
                self._add(chunk)
            if flush in _ZLIB_FLUSH:
                self._add(self._c.flush(_ZLIB_FLUSH[flush]))
        if flush == _FLUSH_FINISH and not self._finished:
            self._add(self._c.flush(zlib.Z_FINISH))
            self._finished = True
        left = len(self._pending) - self._pos
        n = min(left, z.available_bytes_out)
        if n > 0:
            z.output_buffer[z.next_out:z.next_out + n] = self._pending[self._pos:self._pos + n]
            self._pos += n
            z.next_out += n
            z.available_bytes_out -= n
            z.total_bytes_out += n
        if self._finished and self._pos == len(self._pending):
            return Z_STREAM_END
        return Z_OK

    def _add(self, data: bytes) -> None:
        if self._pos:
            self._pending = self._pending[self._pos:]
            self._pos = 0
        self._pending += data

    def end(self) -> int:
        self._c = None
        return Z_OK
