from __future__ import annotations

from dotnet.encoding.encoderfallbackbuffer import EncoderFallbackBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class EncoderReplacementFallbackBuffer(EncoderFallbackBuffer):

    dotnet_name = "System.Text.EncoderReplacementFallbackBuffer"

    def __init__(self, fallback):
        self._units = list(fallback._units) * 2
        self._count = -1
        self._index = -1

    def fallback(self, *args):
        if len(args) == 3:
            high, low, index = args
            if not 0xD800 <= ord(high) <= 0xDBFF:
                raise ArgumentOutOfRangeException("charUnknownHigh", "Valid values are between 55296 and 56319, inclusive.")
            if not 0xDC00 <= ord(low) <= 0xDFFF:
                raise ArgumentOutOfRangeException("charUnknownLow", "Valid values are between 56320 and 57343, inclusive.")
            unknown = high + low
            size = len(self._units)
        else:
            unknown, index = args
            size = len(self._units) // 2
        if self._count >= 1:
            raise ArgumentException(f"Recursive fallback not allowed for character \\\\u{ord(unknown[0]):04X}.",
                                    "chars")
        self._count = size
        self._index = -1
        return self._count != 0

    def get_next_char(self):
        self._count -= 1
        self._index += 1
        if self._count < 0:
            return "\x00"
        if self._count == 0x7FFFFFFF:
            self._count = -1
            return "\x00"
        return chr(self._units[self._index])

    def move_previous(self):
        if self._count >= -1 and self._index >= 0:
            self._index -= 1
            self._count += 1
            return True
        return False

    @property
    def remaining(self):
        return self._count if self._count > 0 else 0

    def reset(self):
        self._count = -1
        self._index = -1
