from __future__ import annotations
import struct


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
    from dotnet.encoding._text import units_of
    from dotnet.encoding.encoding import Encoding
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding.encoding', 'Encoding')

DEFAULT = object()
UTF8_CODE_PAGE = 65001
FAST_STRING = 127 // 3
POOL = 64 * 1024
INDEX_COUNT = "Index and count must refer to a location within the string."


class BinaryWriter:

    dotnet_name = "System.IO.BinaryWriter"

    def __init__(self, output, encoding=DEFAULT, leaveOpen=False):
        if output is None:
            raise ArgumentNullException("output")
        if encoding is DEFAULT:
            encoding = Encoding.UTF8
        if encoding is None:
            raise ArgumentNullException("encoding")
        if not _streamio.can_write(output):
            raise ArgumentException(_ioerrors.NOT_WRITABLE)
        self._out = output
        self._encoding = encoding
        self._leave_open = bool(leaveOpen)
        self._fast_utf8 = encoding.code_page == UTF8_CODE_PAGE and encoding.encoder_fallback.max_char_count <= 1

    def close(self):
        self.dispose(True)

    def dispose(self, disposing=True):
        if disposing:
            if self._leave_open:
                _streamio.flush(self._out)
            else:
                _streamio.close(self._out)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose(True)
        return False

    @property
    def base_stream(self):
        self.flush()
        return self._out

    def flush(self):
        _streamio.flush(self._out)

    def seek(self, offset, origin):
        return _streamio.seek(self._out, offset, origin)

    def _put(self, data):
        _streamio.write(self._out, data)

    def write_boolean(self, value):
        self._put(b"\x01" if value else b"\x00")

    def write_byte(self, value):
        self._put(bytes((value & 0xFF,)))

    def write_s_byte(self, value):
        self._put(bytes((value & 0xFF,)))

    def write_int_16(self, value):
        self._put(struct.pack("<H", value & 0xFFFF))

    def write_u_int_16(self, value):
        self._put(struct.pack("<H", value & 0xFFFF))

    def write_int_32(self, value):
        self._put(struct.pack("<I", value & 0xFFFFFFFF))

    def write_u_int_32(self, value):
        self._put(struct.pack("<I", value & 0xFFFFFFFF))

    def write_int_64(self, value):
        self._put(struct.pack("<Q", value & 0xFFFFFFFFFFFFFFFF))

    def write_u_int_64(self, value):
        self._put(struct.pack("<Q", value & 0xFFFFFFFFFFFFFFFF))

    def write_single(self, value):
        self._put(struct.pack("<f", value))

    def write_double(self, value):
        self._put(struct.pack("<d", value))

    def write_char(self, ch):
        unit = units_of(ch)
        if len(unit) != 1 or 0xD800 <= unit[0] <= 0xDFFF:
            raise ArgumentException(_ioerrors.SURROGATE)
        self._put(bytes(self._encoding.get_bytes([chr(unit[0])])))

    def write_chars(self, chars, index=None, count=None):
        if chars is None:
            raise ArgumentNullException("chars")
        units = units_of(chars) if isinstance(chars, str) else [u for c in chars for u in units_of(c)]
        if index is not None or count is not None:
            if index < 0:
                raise _ioerrors.negative("index", index)
            if count < 0:
                raise _ioerrors.negative("count", count)
            if index > len(units) - count:
                raise ArgumentOutOfRangeException("index", INDEX_COUNT)
            units = units[index:index + count]
        self._put(bytes(self._encoding.get_bytes([chr(u) for u in units])))

    def write_bytes(self, buffer, index=None, count=None):
        if index is None and count is None:
            if buffer is None:
                raise ArgumentNullException("buffer")
            self._put(bytes(buffer))
            return
        _ioerrors.check_buffer(buffer, index, count)
        self._put(bytes(buffer[index:index + count]))

    def write_string(self, value):
        if value is None:
            raise ArgumentNullException("value")
        length = len(units_of(value))
        if self._fast_utf8 and length <= FAST_STRING:
            data = bytes(self._encoding.get_bytes(value))
            self._put(bytes((len(data),)) + data)
            return
        if self._fast_utf8 and length <= POOL // 3:
            data = bytes(self._encoding.get_bytes(value))
            self.write_7_bit_encoded_int(len(data))
            self._put(data)
            return
        self.write_7_bit_encoded_int(self._encoding.get_byte_count(value))
        self._put(bytes(self._encoding.get_bytes(value)))

    def write_7_bit_encoded_int(self, value):
        value &= 0xFFFFFFFF
        while value > 0x7F:
            self.write_byte(value | 0x80)
            value >>= 7
        self.write_byte(value)

    def write_7_bit_encoded_int_64(self, value):
        value &= 0xFFFFFFFFFFFFFFFF
        while value > 0x7F:
            self.write_byte(value | 0x80)
            value >>= 7
        self.write_byte(value)
