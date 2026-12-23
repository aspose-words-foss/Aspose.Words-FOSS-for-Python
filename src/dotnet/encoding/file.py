from __future__ import annotations

from dotnet.encoding.streamwriter import UTF8_NO_BOM
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.encoding import _files
    from dotnet.encoding import _ioerrors
    from dotnet.encoding._filestream import FileStream
    from dotnet.encoding._text import units_of
    from dotnet.encoding.encoding import Encoding
    from dotnet.encoding.streamreader import StreamReader
    from dotnet.encoding.streamwriter import StreamWriter
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    _files = _lazy_import(globals(), '_files', 'dotnet.encoding', '_files')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    FileStream = _lazy_import(globals(), 'FileStream', 'dotnet.encoding._filestream', 'FileStream')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding.encoding', 'Encoding')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding.streamreader', 'StreamReader')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding.streamwriter', 'StreamWriter')

CHUNK = 8192
DEFAULT = object()


def _validate(path, encoding):
    _ioerrors.check_path(path)
    if encoding is None:
        raise ArgumentNullException("encoding")


def _write_to_file(path, mode, contents, encoding):
    preamble = bytes(encoding.get_preamble())
    with _files.open_file(path, mode) as handle:
        offset = handle.tell() if mode == _files.APPEND and handle.seekable() else 0
        units = units_of(contents or "")
        if not units:
            if preamble and offset == 0:
                handle.write(preamble)
            return
        encoder = encoding.get_encoder()
        head = preamble if offset == 0 else b""
        for start in range(0, len(units), CHUNK):
            chunk = units[start:start + CHUNK]
            handle.write(head + encoder._bytes(chunk, start + CHUNK >= len(units)))
            head = b""


class File:

    dotnet_name = "System.IO.File"

    @staticmethod
    def open_text(path):
        _ioerrors.check_path(path)
        return StreamReader(path)

    @staticmethod
    def create_text(path):
        _ioerrors.check_path(path)
        return StreamWriter(path, False)

    @staticmethod
    def create(path):
        _ioerrors.check_path(path)
        return FileStream(path, _files.CREATE_RW)

    @staticmethod
    def open_read(path):
        _ioerrors.check_path(path)
        return FileStream(path, _files.READ)

    @staticmethod
    def read_all_bytes(path):
        _ioerrors.check_path(path)
        with _files.open_file(path, _files.READ) as handle:
            return list(handle.read())

    @staticmethod
    def read_all_text(path, encoding=DEFAULT):
        encoding = Encoding.UTF8 if encoding is DEFAULT else encoding
        _validate(path, encoding)
        with StreamReader(path, encoding, True) as reader:
            return reader.read_to_end()

    @staticmethod
    def read_all_lines(path, encoding=DEFAULT):
        encoding = Encoding.UTF8 if encoding is DEFAULT else encoding
        _validate(path, encoding)
        lines = []
        with StreamReader(path, encoding) as reader:
            line = reader.read_line()
            while line is not None:
                lines.append(line)
                line = reader.read_line()
        return lines

    @staticmethod
    def write_all_text(path, contents, encoding=DEFAULT):
        encoding = UTF8_NO_BOM if encoding is DEFAULT else encoding
        _validate(path, encoding)
        _write_to_file(path, _files.CREATE, contents, encoding)

    @staticmethod
    def append_all_text(path, contents, encoding=DEFAULT):
        encoding = UTF8_NO_BOM if encoding is DEFAULT else encoding
        _validate(path, encoding)
        _write_to_file(path, _files.APPEND, contents, encoding)
