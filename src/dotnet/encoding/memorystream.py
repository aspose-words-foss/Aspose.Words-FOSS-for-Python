from __future__ import annotations
import io


from dotnet.encoding.stream import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import EndOfStreamException
    from dotnet.exceptions import IOException
    from dotnet.exceptions import NotSupportedException
    from dotnet.exceptions import UnauthorizedAccessException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    EndOfStreamException = _lazy_import(globals(), 'EndOfStreamException', 'dotnet.exceptions', 'EndOfStreamException')
    IOException = _lazy_import(globals(), 'IOException', 'dotnet.exceptions', 'IOException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    UnauthorizedAccessException = _lazy_import(globals(), 'UnauthorizedAccessException', 'dotnet.exceptions', 'UnauthorizedAccessException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')

UNSET = object()
MIN_GROWTH = 256
ARRAY_MAX = 0x7FFFFFC7
PARAMS = ("buffer", "index", "count", "writable", "publiclyVisible")
CS_BUFFER = ("buffer", "offset", "count")


class MemoryStream(Stream, io.RawIOBase):

    dotnet_name = "System.IO.MemoryStream"

    def __new__(cls, *args, **kwargs):
        self = super().__new__(cls)
        self._buffer = []
        self._capacity = self._origin = self._position = self._length = 0
        self._is_open = self._expandable = self._writable = self._exposable = True
        return self

    def __init__(self, *args, **kwargs):
        super().__init__()
        if len(args) == 2 and isinstance(args[1], bool):
            args, kwargs = args[:1], dict(kwargs, writable=args[1])
        given = dict(zip(PARAMS, args))
        given.update(kwargs)
        capacity = given.pop("capacity", UNSET)
        first = given.get("buffer")
        if isinstance(first, int) and not isinstance(first, bool):
            capacity = given.pop("buffer")
        self._origin = 0
        self._position = 0
        self._length = 0
        self._is_open = True
        if "buffer" not in given:
            capacity = 0 if capacity is UNSET else capacity
            if capacity < 0:
                raise _ioerrors.negative("capacity", capacity)
            self._buffer = [0] * capacity
            self._capacity = capacity
            self._expandable = self._writable = self._exposable = True
            return
        buffer = given["buffer"]
        if buffer is None:
            raise ArgumentNullException("buffer")
        self._expandable = False
        if "index" not in given and "count" not in given:
            self._buffer = buffer
            self._length = self._capacity = len(buffer)
            self._writable = bool(given.get("writable", True))
            self._exposable = False
            return
        index, count = given["index"], given["count"]
        if index < 0:
            raise _ioerrors.negative("index", index)
        if count < 0:
            raise _ioerrors.negative("count", count)
        if len(buffer) - index < count:
            raise ArgumentException(_ioerrors.OFF_LEN)
        self._buffer = buffer
        self._origin = self._position = index
        self._length = self._capacity = index + count
        self._writable = bool(given.get("writable", True))
        self._exposable = bool(given.get("publiclyVisible", False))

    def _ensure_open(self):
        if not self._is_open:
            raise _ioerrors.closed_stream()

    def _ensure_writable(self):
        if not self._writable:
            raise NotSupportedException(_ioerrors.UNWRITABLE)

    @property
    def closed(self):
        return not self._is_open

    @property
    def can_read(self):
        return self._is_open

    @property
    def can_seek(self):
        return self._is_open

    @property
    def can_write(self):
        return self._writable

    def __del__(self):
        pass

    def close(self):
        self.dispose(True)

    def dispose(self, disposing=None):
        if disposing is None:
            self.close()
            return
        if disposing:
            self._is_open = False
            self._writable = False
            self._expandable = False

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False

    def flush(self):
        pass

    def _ensure_capacity(self, value):
        if value < 0:
            raise IOException(_ioerrors.TOO_LONG)
        if value > self._capacity:
            grown = max(value, MIN_GROWTH)
            if grown < self._capacity * 2:
                grown = self._capacity * 2
            if self._capacity * 2 > ARRAY_MAX:
                grown = max(value, ARRAY_MAX)
            self.capacity = grown
            return True
        return False

    def _clear(self, start, end):
        if end > start:
            self._mutable()
            self._buffer[start:end] = bytes(end - start)

    def _mutable(self):
        if isinstance(self._buffer, bytes):
            self._buffer = bytearray(self._buffer)

    def get_buffer(self):
        if not self._exposable:
            raise UnauthorizedAccessException(_ioerrors.BUFFER_HIDDEN)
        return self._buffer

    @property
    def capacity(self):
        self._ensure_open()
        return self._capacity - self._origin

    @capacity.setter
    def capacity(self, value):
        if value < self.length:
            raise ArgumentOutOfRangeException("value", _ioerrors.SMALL_CAPACITY)
        self._ensure_open()
        if not self._expandable and value != self.capacity:
            raise NotSupportedException(_ioerrors.NOT_EXPANDABLE)
        if self._expandable and value != self._capacity:
            grown = [0] * value
            grown[:self._length] = self._buffer[:self._length]
            self._buffer = grown
            self._capacity = value

    @property
    def length(self):
        self._ensure_open()
        return self._length - self._origin

    @property
    def position(self):
        self._ensure_open()
        return self._position - self._origin

    @position.setter
    def position(self, value):
        if value < 0:
            raise _ioerrors.negative("value", value)
        self._ensure_open()
        if value > _ioerrors.INT_MAX - self._origin:
            raise ArgumentOutOfRangeException("value", _ioerrors.STREAM_LENGTH)
        self._position = self._origin + value

    def _read_span(self, count):
        self._ensure_open()
        end = self._position + count
        if end > self._length:
            self._position = self._length
            raise EndOfStreamException(_ioerrors.END_OF_STREAM)
        data = bytes(self._buffer[self._position:end])
        self._position = end
        return data

    def _emulate_read(self, count):
        self._ensure_open()
        start = self._position
        n = max(min(self._length - self._position, count), 0)
        self._position += n
        return start, n

    def read(self, *args, **kwargs):
        if len(args) + len(kwargs) >= 3:
            given = dict(zip(CS_BUFFER, args), **kwargs)
            buffer, offset, count = given["buffer"], given["offset"], given["count"]
            _ioerrors.check_buffer(buffer, offset, count)
            data = self._read(count)
            buffer[offset:offset + len(data)] = data
            return len(data)
        return self._read(args[0] if args else kwargs.get("size", -1))

    def _read(self, size):
        self._ensure_open()
        n = self._length - self._position
        if size is not None and 0 <= size < n:
            n = size
        if n <= 0:
            return b""
        data = bytes(self._buffer[self._position:self._position + n])
        self._position += n
        return data

    def readall(self):
        return self.read()

    def readinto(self, b):
        data = self.read(len(b))
        b[:len(data)] = data
        return len(data)

    def read_byte(self):
        self._ensure_open()
        if self._position >= self._length:
            return -1
        self._position += 1
        return self._buffer[self._position - 1]

    def _copy_to(self, destination):
        self._ensure_open()
        start, n = self._emulate_read(self._length - self._position)
        if n > 0:
            _streamio.write(destination, bytes(self._buffer[start:start + n]))

    def seek(self, offset, whence=io.SEEK_SET):
        self._ensure_open()
        if whence == io.SEEK_SET:
            base = self._origin
        elif whence == io.SEEK_CUR:
            base = self._position
        elif whence == io.SEEK_END:
            base = self._length
        else:
            raise ArgumentException(_ioerrors.SEEK_ORIGIN)
        if offset > _ioerrors.INT_MAX - base:
            raise ArgumentOutOfRangeException("offset", _ioerrors.STREAM_LENGTH)
        if base + offset < self._origin:
            raise IOException(_ioerrors.SEEK_BEFORE)
        self._position = base + offset
        return self._position - self._origin

    def tell(self):
        return self.position

    def set_length(self, value):
        if value < 0 or value > _ioerrors.INT_MAX:
            raise ArgumentOutOfRangeException("value", _ioerrors.STREAM_LENGTH)
        self._ensure_writable()
        if value > _ioerrors.INT_MAX - self._origin:
            raise ArgumentOutOfRangeException("value", _ioerrors.STREAM_LENGTH)
        length = self._origin + value
        grown = self._ensure_capacity(length)
        if not grown and length > self._length:
            self._clear(self._length, length)
        self._length = length
        if self._position > length:
            self._position = length

    def truncate(self, size=None):
        size = self.position if size is None else size
        self.set_length(size)
        return size

    def to_array(self):
        return list(self._buffer[self._origin:self._length])

    def write(self, *args, **kwargs):
        if len(args) + len(kwargs) >= 3:
            given = dict(zip(CS_BUFFER, args), **kwargs)
            buffer, offset, count = given["buffer"], given["offset"], given["count"]
            _ioerrors.check_buffer(buffer, offset, count)
            self._write(bytes(buffer[offset:offset + count]))
            return None
        return self._write(args[0] if args else kwargs["b"])

    def _write(self, b):
        self._ensure_open()
        self._ensure_writable()
        data = bytes(b)
        end = self._position + len(data)
        if end > self._length:
            must_zero = self._position > self._length
            if end > self._capacity and self._ensure_capacity(end):
                must_zero = False
            if must_zero:
                self._clear(self._length, end)
            self._length = end
        self._mutable()
        self._buffer[self._position:end] = data
        self._position = end
        return len(data)

    def write_byte(self, value):
        self._ensure_open()
        self._ensure_writable()
        if self._position >= self._length:
            length = self._position + 1
            must_zero = self._position > self._length
            if length >= self._capacity and self._ensure_capacity(length):
                must_zero = False
            if must_zero:
                self._clear(self._length, self._position)
            self._length = length
        self._mutable()
        self._buffer[self._position] = value & 0xFF
        self._position += 1

    def write_to(self, stream):
        if stream is None:
            raise ArgumentNullException("stream")
        self._ensure_open()
        _streamio.write(stream, bytes(self._buffer[self._origin:self._length]))

