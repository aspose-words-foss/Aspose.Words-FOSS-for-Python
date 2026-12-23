from __future__ import annotations

from dotnet.encoding.textwriter import TextWriter
from dotnet.encoding.utf8encoding import UTF8Encoding
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _files
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
    from dotnet.encoding.textwriter import chars
    from dotnet.encoding.textwriter import units
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _files = _lazy_import(globals(), '_files', 'dotnet.encoding', '_files')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')
    chars = _lazy_import(globals(), 'chars', 'dotnet.encoding.textwriter', 'chars')
    units = _lazy_import(globals(), 'units', 'dotnet.encoding.textwriter', 'units')

DEFAULT_BUFFER_SIZE = 1024
MIN_BUFFER_SIZE = 128
SMALL_WRITE = 4
STREAM_ARGS = ("encoding", "bufferSize", "leaveOpen")
PATH_ARGS = ("append", "encoding", "bufferSize")

UTF8_NO_BOM = UTF8Encoding(False, True)


class StreamWriter(TextWriter):

    dotnet_name = "System.IO.StreamWriter"

    def __init__(self, stream, *args, **kwargs):
        super().__init__()
        given = dict(zip(PATH_ARGS if isinstance(stream, str) else STREAM_ARGS, args))
        given.update(kwargs)
        encoding = given.get("encoding")
        bufferSize = given.get("bufferSize", -1)
        leaveOpen = given.get("leaveOpen", False)
        if isinstance(stream, str):
            _ioerrors.check_path(stream)
            if bufferSize == -1:
                bufferSize = DEFAULT_BUFFER_SIZE
            if bufferSize <= 0:
                raise _ioerrors.not_positive("bufferSize", bufferSize)
            mode = _files.APPEND if given.get("append", False) else _files.CREATE
            stream, leaveOpen = _files.open_file(stream, mode), False
        if stream is None:
            raise ArgumentNullException("stream")
        if not _streamio.can_write(stream):
            raise ArgumentException(_ioerrors.NOT_WRITABLE)
        if bufferSize == -1:
            bufferSize = DEFAULT_BUFFER_SIZE
        if bufferSize <= 0:
            raise _ioerrors.not_positive("bufferSize", bufferSize)
        self._stream = stream
        self._encoding = encoding if encoding is not None else UTF8_NO_BOM
        self._encoder = self._encoding.get_encoder()
        self._capacity = max(bufferSize, MIN_BUFFER_SIZE)
        self._buffer = []
        self._char_len = self._capacity
        self._have_written_preamble = _streamio.can_seek(stream) and _streamio.tell(stream) > 0
        self._closable = not leaveOpen
        self._auto_flush = False
        self._disposed = False

    def _check_disposed(self):
        if self._disposed:
            raise ObjectDisposedException(type(self).__name__, _ioerrors.WRITER_CLOSED)

    def dispose(self, disposing=True):
        try:
            if not self._disposed and disposing:
                self._flush(True, True)
        finally:
            if self._closable and not self._disposed:
                try:
                    if disposing:
                        _streamio.close(self._stream)
                finally:
                    self._disposed = True
                    self._char_len = 0

    def flush(self):
        self._flush(True, True)

    def _flush(self, flush_stream, flush_encoder):
        self._check_disposed()
        if not self._buffer and not flush_stream and not flush_encoder:
            return
        if not self._have_written_preamble:
            self._have_written_preamble = True
            preamble = self._encoding.get_preamble()
            if preamble:
                _streamio.write(self._stream, bytes(preamble))
        data = self._encoder._bytes(self._buffer, flush_encoder)
        self._buffer = []
        if data:
            _streamio.write(self._stream, data)
        if flush_stream:
            _streamio.flush(self._stream)

    @property
    def auto_flush(self):
        return self._auto_flush

    @auto_flush.setter
    def auto_flush(self, value):
        self._auto_flush = bool(value)
        if value:
            self._flush(True, False)

    @property
    def base_stream(self):
        return self._stream

    @property
    def encoding(self):
        return self._encoding

    def _write_units(self, picked, newline):
        if len(picked) <= SMALL_WRITE and len(picked) <= self._char_len - len(self._buffer):
            self._buffer.extend(picked)
        else:
            self._check_disposed()
            at = 0
            while at < len(picked):
                if len(self._buffer) == self._capacity:
                    self._flush(False, False)
                n = min(self._capacity - len(self._buffer), len(picked) - at)
                self._buffer.extend(picked[at:at + n])
                at += n
        if newline:
            for unit in units(self.new_line):
                if len(self._buffer) == self._char_len:
                    self._flush(False, False)
                self._buffer.append(unit)
        if self._auto_flush:
            self._flush(True, False)

    def write(self, value, index=None, count=None):
        if index is not None or count is not None:
            self._write_units(chars(value, index, count), False)
        else:
            self._write_units(units(value), False)

    def write_line(self, value=None, index=None, count=None):
        if index is not None or count is not None:
            self._write_units(chars(value, index, count), False)
            self._write_units([], True)
        else:
            self._write_units(units(value), True)
