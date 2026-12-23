from __future__ import annotations

from dotnet.encoding.memorystream import MemoryStream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import NotSupportedException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')

DEFAULT_COPY_BUFFER = 81920
ZERO_FILL = 81920


def length(s):
    if getattr(type(s), "length", None) is not None:
        return s.length
    _streamio.check_open(s)
    if not _streamio.can_seek(s):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)
    position = s.tell()
    end = s.seek(0, 2)
    s.seek(position, 0)
    return end


def read(s, buffer, offset, count):
    _ioerrors.check_buffer(buffer, offset, count)
    data = _streamio.read(s, count)
    buffer[offset:offset + len(data)] = data
    return len(data)


def write(s, buffer, offset, count):
    _ioerrors.check_buffer(buffer, offset, count)
    _streamio.write(s, bytes(buffer[offset:offset + count]))


def read_byte(s):
    return _streamio.read_byte(s)


def write_byte(s, value):
    _streamio.write_byte(s, value)


def _copy_buffer_size(s):
    if not _streamio.can_seek(s):
        return DEFAULT_COPY_BUFFER
    total, position = length(s), _streamio.tell(s)
    if total <= position:
        return 1
    return min(DEFAULT_COPY_BUFFER, total - position)


def _check_target(destination, bufferSize):
    if destination is None:
        raise ArgumentNullException("destination")
    if bufferSize <= 0:
        raise _ioerrors.not_positive("bufferSize", bufferSize)
    if not _streamio.can_write(destination):
        if _streamio.can_read(destination):
            raise NotSupportedException(_ioerrors.UNWRITABLE)
        raise _ioerrors.closed_stream(type(destination).__name__)


def copy_to(s, destination, bufferSize=None):
    if bufferSize is None:
        bufferSize = _copy_buffer_size(s)
    _check_target(destination, bufferSize)
    if type(s) is MemoryStream:
        s._copy_to(destination)
        return
    if not _streamio.can_read(s):
        if _streamio.can_write(s):
            raise NotSupportedException(_ioerrors.UNREADABLE)
        raise _ioerrors.closed_stream(type(s).__name__)
    while True:
        data = _streamio.read(s, bufferSize)
        if not data:
            return
        _streamio.write(destination, data)


def set_length(s, value):
    own = getattr(s, "set_length", None)
    if callable(own):
        own(value)
        return
    _streamio.check_open(s)
    if not _streamio.can_seek(s):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)
    if not _streamio.can_write(s):
        raise NotSupportedException(_ioerrors.UNWRITABLE)
    if value < 0 or value > _ioerrors.INT_MAX:
        raise ArgumentOutOfRangeException("value", _ioerrors.STREAM_LENGTH)
    position = s.tell()
    end = s.seek(0, 2)
    if value < end:
        s.truncate(value)
    while end < value:
        n = min(value - end, ZERO_FILL)
        _streamio.write(s, bytes(n))
        end += n
    s.seek(min(position, value), 0)
