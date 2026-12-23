from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _ioerrors
    from dotnet.encoding._text import text_of
else:
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')

NO_BUFFER = object()
BLOCK = 4096


class TextReader:

    dotnet_name = "System.IO.TextReader"

    def close(self):
        self.dispose(True)

    def dispose(self, disposing=True):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose(True)
        return False

    def peek(self):
        return -1

    def read(self, buffer=NO_BUFFER, index=0, count=0):
        if buffer is NO_BUFFER:
            return -1
        _ioerrors.check_array(buffer, index, count)
        n = 0
        while n < count:
            ch = self.read()
            if ch == -1:
                break
            buffer[index + n] = chr(ch)
            n += 1
        return n

    def read_block(self, buffer, index, count):
        n = 0
        while True:
            i = self.read(buffer, index + n, count - n)
            n += i
            if i <= 0 or n >= count:
                return n

    def read_to_end(self):
        chars = ["\0"] * BLOCK
        parts = []
        while True:
            n = self.read(chars, 0, BLOCK)
            if n == 0:
                return text_of("".join(parts))
            parts.append("".join(chars[:n]))

    def read_line(self):
        parts = []
        while True:
            ch = self.read()
            if ch == -1:
                break
            if ch in (0x0D, 0x0A):
                if ch == 0x0D and self.peek() == 0x0A:
                    self.read()
                return text_of("".join(parts))
            parts.append(chr(ch))
        return text_of("".join(parts)) if parts else None
