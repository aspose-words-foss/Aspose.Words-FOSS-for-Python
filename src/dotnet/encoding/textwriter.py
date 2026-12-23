from __future__ import annotations
import os

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _ioerrors
    from dotnet.encoding._text import units_of
else:
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')

NEW_LINE = os.linesep


def units(value):
    if value is None:
        return []
    if isinstance(value, str):
        return units_of(value)
    out = []
    for item in value:
        out.extend(units_of(item))
    return out


def chars(value, index, count):
    picked = None if value is None else units(value)
    _ioerrors.check_array(picked, index, count)
    return picked[index:index + count]


class TextWriter:

    dotnet_name = "System.IO.TextWriter"

    def __init__(self):
        self._new_line = NEW_LINE

    @property
    def new_line(self):
        return self._new_line

    @new_line.setter
    def new_line(self, value):
        self._new_line = NEW_LINE if value is None else value

    @property
    def encoding(self):
        raise NotImplementedError

    def close(self):
        self.dispose(True)

    def dispose(self, disposing=True):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose(True)
        return False

    def flush(self):
        pass

    def write(self, value, index=None, count=None):
        if index is not None or count is not None:
            chars(value, index, count)

    def write_line(self, value=None, index=None, count=None):
        if index is not None or count is not None:
            self.write(value, index, count)
        else:
            self.write(value)
        self.write(self._new_line)
