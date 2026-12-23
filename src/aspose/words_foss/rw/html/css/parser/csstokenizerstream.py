from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import unicodeutil
    from dotnet.exceptions import InvalidOperationException
else:
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssTokenizerStream:
    EofChar: str = '\0'
    __look_ahead_buffer_depth: int = 3
    __reconsume_buffer_depth: int = 1

    def __init__(self, css: str) -> None:
        units: list[str] = []
        for ch in css:
            code = ord(ch)
            if code > 0xFFFF:
                code -= 0x10000
                units.append(chr(0xD800 + (code >> 10)))
                units.append(chr(0xDC00 + (code & 0x3FF)))
            else:
                units.append(ch)
        self.__css: str = ''.join(units)
        self.__position_in_css: int = 0
        self.__buffer: list[str] = ['\0'] * (
            self.__look_ahead_buffer_depth + self.__reconsume_buffer_depth + 1
        )
        self.__position_in_buffer: int = self.__reconsume_buffer_depth
        for i in range(self.__position_in_buffer + 1, len(self.__buffer)):
            self.__buffer[i] = self.read_next_char()

    def consume_char(self) -> bool:
        if self.__position_in_buffer < self.__reconsume_buffer_depth:
            self.__position_in_buffer += 1
        else:
            # Shift the look-ahead buffer forward.
            for i in range(1, len(self.__buffer)):
                self.__buffer[i - 1] = self.__buffer[i]
            # Read another character.
            self.__buffer[len(self.__buffer) - 1] = self.read_next_char()
        return self.__buffer[self.__position_in_buffer] != self.EofChar

    @property
    def current(self) -> str:
        return self.__buffer[self.__position_in_buffer]

    def is_at_eof(self) -> bool:
        return self.next == self.EofChar

    @property
    def next(self) -> str:
        return self.__buffer[self.__position_in_buffer + 1]

    @property
    def next_2(self) -> str:
        return self.__buffer[self.__position_in_buffer + 2]

    @property
    def next_3(self) -> str:
        return self.__buffer[self.__position_in_buffer + 3]

    def read_next_char(self) -> str:
        if self.__position_in_css >= len(self.__css):
            return self.EofChar

        next_char = self.__css[self.__position_in_css]
        self.__position_in_css += 1

        if next_char == '\r':
            # Replace "\r\n" with a single '\n' character.
            if (self.__position_in_css < len(self.__css)
                    and self.__css[self.__position_in_css] == '\n'):
                self.__position_in_css += 1
            # Normalize line endings.
            return '\n'
        if next_char == '\f':
            # Normalize line endings.
            return '\n'
        if next_char == '\0':
            # Replace zeroes.
            return unicodeutil.ReplacementChar
        return next_char

    def reconsume_char(self) -> None:
        if self.__position_in_buffer > 0:
            self.__position_in_buffer -= 1
            return
        raise InvalidOperationException("Tried to reconsume too many characters.")