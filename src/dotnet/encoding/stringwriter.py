from __future__ import annotations

from dotnet.encoding.textwriter import TextWriter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding._text import text_of
    from dotnet.encoding.textwriter import chars
    from dotnet.encoding.textwriter import units
    from dotnet.encoding.unicodeencoding import UnicodeEncoding
else:
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    chars = _lazy_import(globals(), 'chars', 'dotnet.encoding.textwriter', 'chars')
    units = _lazy_import(globals(), 'units', 'dotnet.encoding.textwriter', 'units')
    UnicodeEncoding = _lazy_import(globals(), 'UnicodeEncoding', 'dotnet.encoding.unicodeencoding', 'UnicodeEncoding')


class StringWriter(TextWriter):

    dotnet_name = "System.IO.StringWriter"

    def __init__(self):
        super().__init__()
        self._parts = []
        self._is_open = True
        self._encoding = None

    def dispose(self, disposing=True):
        self._is_open = False

    @property
    def encoding(self):
        if self._encoding is None:
            self._encoding = UnicodeEncoding(False, False)
        return self._encoding

    def _check_open(self):
        if not self._is_open:
            raise ObjectDisposedException(None, _ioerrors.WRITER_CLOSED)

    def write(self, value, index=None, count=None):
        if index is not None or count is not None:
            picked = chars(value, index, count)
            self._check_open()
        else:
            self._check_open()
            picked = units(value)
        self._parts.append("".join(map(chr, picked)))

    def write_line(self, value=None, index=None, count=None):
        if index is not None or count is not None:
            self.write(value, index, count)
        else:
            self.write(value)
        self.write(self.new_line)

    def to_string(self):
        return text_of("".join(self._parts))

    def __str__(self):
        return self.to_string()
