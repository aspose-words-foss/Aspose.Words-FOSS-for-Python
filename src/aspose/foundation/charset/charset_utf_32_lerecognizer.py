from __future__ import annotations
from aspose.foundation.charset.charset_utf_32recognizer import Charset_UTF_32Recognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class Charset_UTF_32_LERecognizer(Charset_UTF_32Recognizer):
    def get_char(self, input: list[int], index: int) -> int:
        for i in (index + 3, index + 2, index + 1, index + 0):
            if not (0 <= i < len(input)):
                raise IndexOutOfRangeException()
        value = (
            ((input[index + 3] & 0xFF) << 24)
            | ((input[index + 2] & 0xFF) << 16)
            | ((input[index + 1] & 0xFF) << 8)
            | (input[index + 0] & 0xFF)
        )
        # The C# int is 32-bit signed: a high byte of 0x80 or more makes it negative.
        if value >= 0x80000000:
            value -= 0x100000000
        return value

    def get_name(self) -> str:
        return "UTF-32LE"