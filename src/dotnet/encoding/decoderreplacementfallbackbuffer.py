from __future__ import annotations

from dotnet.encoding.decoderfallbackbuffer import DecoderFallbackBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class DecoderReplacementFallbackBuffer(DecoderFallbackBuffer):

    dotnet_name = "System.Text.DecoderReplacementFallbackBuffer"

    def __init__(self, fallback):
        self._units = list(fallback._units)
        self._count = -1
        self._index = -1

    def fallback(self, bytesUnknown, index):
        if self._count >= 1:
            raise ArgumentException("Recursive fallback not allowed for bytes " +
                                    "".join(f"\\\\x{b:02X}" for b in bytesUnknown) + ".", "chars")
        if not self._units:
            return False
        self._count = len(self._units)
        self._index = -1
        return True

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
