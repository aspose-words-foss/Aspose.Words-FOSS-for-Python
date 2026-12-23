from __future__ import annotations
import io


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import EndOfStreamException
    from dotnet.exceptions import IOException
    from dotnet.exceptions import NotSupportedException
    from dotnet.encoding import _ioerrors
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    EndOfStreamException = _lazy_import(globals(), 'EndOfStreamException', 'dotnet.exceptions', 'EndOfStreamException')
    IOException = _lazy_import(globals(), 'IOException', 'dotnet.exceptions', 'IOException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')

ORIGINS = (io.SEEK_SET, io.SEEK_CUR, io.SEEK_END)


def closed(stream):
    return bool(getattr(stream, "closed", False))


def _able(stream, name):
    if closed(stream):
        return False
    probe = getattr(stream, name, None)
    if probe is None:
        return False
    try:
        return bool(probe())
    except ValueError:
        return False


def can_read(stream):
    return _able(stream, "readable")


def can_write(stream):
    return _able(stream, "writable")


def can_seek(stream):
    return _able(stream, "seekable")


def check_open(stream):
    if closed(stream):
        raise _ioerrors.closed_stream()


def read(stream, count):
    check_open(stream)
    if not can_read(stream):
        raise NotSupportedException(_ioerrors.UNREADABLE)
    data = stream.read(count)
    return b"" if data is None else bytes(data)


def read_byte(stream):
    data = read(stream, 1)
    return data[0] if data else -1


def read_exactly(stream, count):
    parts, got = [], 0
    while got < count:
        data = read(stream, count - got)
        if not data:
            raise EndOfStreamException(_ioerrors.END_OF_STREAM)
        parts.append(data)
        got += len(data)
    return b"".join(parts)


def read_at_least(stream, count):
    parts, got = [], 0
    while got < count:
        data = read(stream, count - got)
        if not data:
            break
        parts.append(data)
        got += len(data)
    return b"".join(parts)


def write(stream, data):
    check_open(stream)
    if not can_write(stream):
        raise NotSupportedException(_ioerrors.UNWRITABLE)
    view = memoryview(bytes(data))
    while True:
        written = stream.write(view)
        if written is None or written >= len(view):
            return
        view = view[written:]


def write_byte(stream, value):
    write(stream, bytes((value & 0xFF,)))


def seek(stream, offset, origin):
    check_open(stream)
    if not can_seek(stream):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)
    if origin not in ORIGINS:
        raise ArgumentException(_ioerrors.SEEK_ORIGIN)
    try:
        return stream.seek(offset, origin)
    except ValueError:
        raise IOException(_ioerrors.SEEK_BEFORE) from None


def tell(stream):
    check_open(stream)
    if not can_seek(stream):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)
    return stream.tell()


def flush(stream):
    if not closed(stream):
        stream.flush()


def close(stream):
    stream.close()
