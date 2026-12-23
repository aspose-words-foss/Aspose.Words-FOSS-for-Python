from __future__ import annotations
import os


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import DirectoryNotFoundException
    from dotnet.exceptions import FileNotFoundException
    from dotnet.exceptions import UnauthorizedAccessException
    from dotnet.encoding import _ioerrors
else:
    DirectoryNotFoundException = _lazy_import(globals(), 'DirectoryNotFoundException', 'dotnet.exceptions', 'DirectoryNotFoundException')
    FileNotFoundException = _lazy_import(globals(), 'FileNotFoundException', 'dotnet.exceptions', 'FileNotFoundException')
    UnauthorizedAccessException = _lazy_import(globals(), 'UnauthorizedAccessException', 'dotnet.exceptions', 'UnauthorizedAccessException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')

READ = "rb"
CREATE = "wb"
CREATE_RW = "w+b"
APPEND = "ab"


def full_path(path):
    return os.path.abspath(path)


def open_file(path, mode):
    full = full_path(path)
    try:
        return open(full, mode)
    except FileNotFoundError:
        if os.path.isdir(os.path.dirname(full)):
            raise FileNotFoundException(_ioerrors.MISSING_FILE.format(full), full) from None
        raise DirectoryNotFoundException(_ioerrors.MISSING_PART.format(full)) from None
    except (IsADirectoryError, PermissionError):
        raise UnauthorizedAccessException(_ioerrors.DENIED.format(full)) from None
