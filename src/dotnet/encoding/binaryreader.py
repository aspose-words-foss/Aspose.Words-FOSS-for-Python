from __future__ import annotations
import struct


from dotnet.encoding.memorystream import MemoryStream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import EndOfStreamException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import IOException
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
    from dotnet.encoding._text import text_of
    from dotnet.encoding.encoding import Encoding
    from dotnet.encoding.unicodeencoding import UnicodeEncoding
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    EndOfStreamException = _lazy_import(globals(), 'EndOfStreamException', 'dotnet.exceptions', 'EndOfStreamException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    IOException = _lazy_import(globals(), 'IOException', 'dotnet.exceptions', 'IOException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding.encoding', 'Encoding')
    UnicodeEncoding = _lazy_import(globals(), 'UnicodeEncoding', 'dotnet.encoding.unicodeencoding', 'UnicodeEncoding')

MAX_CHAR_BYTES = 128
DEFAULT = object()
NO_BUFFER = object()
INT_7_BYTES = 4
LONG_7_BYTES = 9


class BinaryReader:

    dotnet_name = "System.IO.BinaryReader"

    def __init__(self, input, encoding=DEFAULT, leaveOpen=False):
        if input is None:
            raise ArgumentNullException("input")
        if encoding is DEFAULT:
            encoding = Encoding.UTF8
        if encoding is None:
            raise ArgumentNullException("encoding")
        if not _streamio.can_read(input):
            raise ArgumentException(_ioerrors.NOT_READABLE)
        self._stream = input
        self._encoding = encoding
        self._decoder = None
        self._max_chars = encoding.get_max_char_count(MAX_CHAR_BYTES)
        self._two_bytes = isinstance(encoding, UnicodeEncoding)
        self._is_memory = type(input) is MemoryStream
        self._leave_open = bool(leaveOpen)
        self._disposed = False

    @property
    def base_stream(self):
        return self._stream

    def dispose(self, disposing=True):
        if not self._disposed:
            if disposing and not self._leave_open:
                _streamio.close(self._stream)
            self._disposed = True

    def close(self):
        self.dispose(True)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose(True)
        return False

    def _check_disposed(self):
        if self._disposed:
            raise ObjectDisposedException(None, _ioerrors.FILE_CLOSED)

    def _get_decoder(self):
        if self._decoder is None:
            self._decoder = self._encoding.get_decoder()
        return self._decoder

    def peek_char(self):
        self._check_disposed()
        if not _streamio.can_seek(self._stream):
            return -1
        position = _streamio.tell(self._stream)
        ch = self.read()
        _streamio.seek(self._stream, position, 0)
        return ch

    def read(self, buffer=NO_BUFFER, index=0, count=0):
        if buffer is NO_BUFFER:
            return self._read_one()
        if buffer is None:
            raise ArgumentNullException("buffer")
        if index < 0:
            raise _ioerrors.negative("index", index)
        if count < 0:
            raise _ioerrors.negative("count", count)
        if len(buffer) - index < count:
            raise ArgumentException(_ioerrors.OFF_LEN)
        self._check_disposed()
        if isinstance(buffer, list) and buffer and isinstance(buffer[0], str):
            got = self._read_chars(count)
            buffer[index:index + len(got)] = list(got)
            return len(got)
        data = _streamio.read(self._stream, count)
        buffer[index:index + len(data)] = data
        return len(data)

    def _read_one(self):
        self._check_disposed()
        seekable = _streamio.can_seek(self._stream)
        saved = _streamio.tell(self._stream) if seekable else 0
        decoder = self._get_decoder()
        while True:
            width = 2 if self._two_bytes else 1
            first = _streamio.read_byte(self._stream)
            data = [first]
            if first == -1:
                width = 0
            if width == 2:
                second = _streamio.read_byte(self._stream)
                data.append(second)
                if second == -1:
                    width = 1
            if width == 0:
                return -1
            try:
                got = decoder._read(bytes(b & 0xFF for b in data[:width]), 0, width, False, 1)
            except Exception:
                if _streamio.can_seek(self._stream):
                    _streamio.seek(self._stream, saved - _streamio.tell(self._stream), 1)
                raise
            if got:
                return ord(got)

    def read_char(self):
        value = self.read()
        if value == -1:
            raise EndOfStreamException(_ioerrors.END_OF_STREAM)
        return chr(value)

    def read_byte(self):
        self._check_disposed()
        value = _streamio.read_byte(self._stream)
        if value == -1:
            raise EndOfStreamException(_ioerrors.END_OF_STREAM)
        return value

    def read_s_byte(self):
        value = self.read_byte()
        return value - 256 if value > 127 else value

    def read_boolean(self):
        return self.read_byte() != 0

    def _internal_read(self, count):
        if self._is_memory:
            return self._stream._read_span(count)
        self._check_disposed()
        return _streamio.read_exactly(self._stream, count)

    def read_int_16(self):
        return struct.unpack("<h", self._internal_read(2))[0]

    def read_u_int_16(self):
        return struct.unpack("<H", self._internal_read(2))[0]

    def read_int_32(self):
        return struct.unpack("<i", self._internal_read(4))[0]

    def read_u_int_32(self):
        return struct.unpack("<I", self._internal_read(4))[0]

    def read_int_64(self):
        return struct.unpack("<q", self._internal_read(8))[0]

    def read_u_int_64(self):
        return struct.unpack("<Q", self._internal_read(8))[0]

    def read_single(self):
        return struct.unpack("<f", self._internal_read(4))[0]

    def read_double(self):
        return struct.unpack("<d", self._internal_read(8))[0]

    def read_string(self):
        self._check_disposed()
        length = self.read_7_bit_encoded_int()
        if length < 0:
            raise IOException(_ioerrors.STRING_LENGTH.format(length))
        if length == 0:
            return ""
        parts = []
        position = 0
        while True:
            data = _streamio.read(self._stream, min(MAX_CHAR_BYTES, length - position))
            if not data:
                raise EndOfStreamException(_ioerrors.END_OF_STREAM)
            if position == 0 and len(data) == length:
                return self._encoding.get_string(data)
            parts.append(self._get_decoder()._read(data, 0, len(data), False))
            position += len(data)
            if position >= length:
                return text_of("".join(parts))

    def _read_chars(self, count):
        decoder = self._get_decoder()
        parts, total = [], 0
        while total < count:
            room = count - total
            n = room * 2 if self._two_bytes else room
            if n > 1 and (not self._encoding._corelib or decoder._has_state):
                n -= 1
                if self._two_bytes and n > 2:
                    n -= 2
            if self._is_memory:
                start, n = self._stream._emulate_read(n)
                data = bytes(self._stream._buffer[start:start + n])
            else:
                data = _streamio.read(self._stream, min(n, MAX_CHAR_BYTES))
            if not data:
                break
            got = decoder._read(data, 0, len(data), False, room)
            parts.append(got)
            total += len(got)
        return "".join(parts)

    def read_chars(self, count):
        if count < 0:
            raise _ioerrors.negative("count", count)
        self._check_disposed()
        if count == 0:
            return []
        return list(self._read_chars(count))

    def read_bytes(self, count):
        if count < 0:
            raise _ioerrors.negative("count", count)
        self._check_disposed()
        if count == 0:
            return []
        return list(_streamio.read_at_least(self._stream, count))

    def read_7_bit_encoded_int(self):
        result = 0
        for shift in range(0, INT_7_BYTES * 7, 7):
            byte = self.read_byte()
            result |= (byte & 0x7F) << shift
            if byte <= 0x7F:
                return _signed(result, 32)
        byte = self.read_byte()
        if byte > 0b1111:
            raise FormatException(_ioerrors.BAD_7_BIT)
        return _signed(result | byte << (INT_7_BYTES * 7), 32)

    def read_7_bit_encoded_int_64(self):
        result = 0
        for shift in range(0, LONG_7_BYTES * 7, 7):
            byte = self.read_byte()
            result |= (byte & 0x7F) << shift
            if byte <= 0x7F:
                return _signed(result, 64)
        byte = self.read_byte()
        if byte > 0b1:
            raise FormatException(_ioerrors.BAD_7_BIT)
        return _signed(result | byte << (LONG_7_BYTES * 7), 64)


def _signed(value, bits):
    value &= (1 << bits) - 1
    return value - (1 << bits) if value >> (bits - 1) else value
