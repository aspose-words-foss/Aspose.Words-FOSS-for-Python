from __future__ import annotations
import io


from dotnet.encoding.stream import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _files
    from dotnet.encoding import _ioerrors
else:
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _files = _lazy_import(globals(), '_files', 'dotnet.encoding', '_files')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')


class FileStream(Stream):

    dotnet_name = "System.IO.FileStream"

    def __init__(self, path, mode):
        self._file = _files.open_file(path, mode)
        self._name = _files.full_path(path)

    def _open(self):
        if self._file.closed:
            raise ObjectDisposedException(None, _ioerrors.FILE_CLOSED)
        return self._file

    @property
    def name(self):
        return self._name

    @property
    def can_read(self):
        return not self._file.closed and self._file.readable()

    @property
    def can_seek(self):
        return not self._file.closed and self._file.seekable()

    @property
    def can_write(self):
        return not self._file.closed and self._file.writable()

    @property
    def length(self):
        f = self._open()
        at = f.tell()
        end = f.seek(0, io.SEEK_END)
        f.seek(at)
        return end

    @property
    def position(self):
        return self._open().tell()

    @position.setter
    def position(self, value):
        if value < 0:
            raise _ioerrors.negative("value", value)
        self._open().seek(value)

    def read(self, buffer, offset, count):
        _ioerrors.check_buffer(buffer, offset, count)
        data = self._open().read(count)
        buffer[offset:offset + len(data)] = data
        return len(data)

    def write(self, buffer, offset, count):
        _ioerrors.check_buffer(buffer, offset, count)
        self._open().write(bytes(buffer[offset:offset + count]))

    def seek(self, offset, origin):
        return self._open().seek(offset, origin)

    def set_length(self, value):
        self._open().truncate(value)

    def flush(self):
        self._open().flush()

    def dispose(self, disposing):
        if disposing:
            self._file.close()
