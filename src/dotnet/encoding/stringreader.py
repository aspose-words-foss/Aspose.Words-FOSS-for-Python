from __future__ import annotations
import re


from dotnet.encoding.textreader import NO_BUFFER, TextReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding._text import text_of
    from dotnet.encoding._text import unit_text
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    unit_text = _lazy_import(globals(), 'unit_text', 'dotnet.encoding._text', 'unit_text')

NEWLINE = re.compile("[\r\n]")


class StringReader(TextReader):

    dotnet_name = "System.IO.StringReader"

    def __init__(self, s):
        if s is None:
            raise ArgumentNullException("s")
        self._s = unit_text(s)
        self._pos = 0

    def _text(self):
        if self._s is None:
            raise ObjectDisposedException(None, _ioerrors.READER_CLOSED)
        return self._s

    def dispose(self, disposing=True):
        self._s = None
        self._pos = 0

    def peek(self):
        s = self._text()
        return ord(s[self._pos]) if self._pos < len(s) else -1

    def read(self, buffer=NO_BUFFER, index=0, count=0):
        if buffer is NO_BUFFER:
            s = self._text()
            if self._pos < len(s):
                self._pos += 1
                return ord(s[self._pos - 1])
            return -1
        _ioerrors.check_array(buffer, index, count)
        s = self._text()
        n = len(s) - self._pos
        if n > 0:
            n = min(n, count)
            buffer[index:index + n] = list(s[self._pos:self._pos + n])
            self._pos += n
        return n

    def read_to_end(self):
        s = self._text()
        start, self._pos = self._pos, len(s)
        return text_of(s[start:])

    def read_line(self):
        s = self._text()
        pos = self._pos
        if pos >= len(s):
            return None
        found = NEWLINE.search(s, pos)
        if found is None:
            self._pos = len(s)
            return text_of(s[pos:])
        result = s[pos:found.start()]
        pos = found.start() + 1
        if found.group() == "\r" and pos < len(s) and s[pos] == "\n":
            pos += 1
        self._pos = pos
        return text_of(result)
