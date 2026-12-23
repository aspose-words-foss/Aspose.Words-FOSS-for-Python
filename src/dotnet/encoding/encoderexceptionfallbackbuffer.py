from __future__ import annotations

from dotnet.encoding.encoderfallbackbuffer import EncoderFallbackBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.encoding.encoderfallbackexception import EncoderFallbackException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    EncoderFallbackException = _lazy_import(globals(), 'EncoderFallbackException', 'dotnet.encoding.encoderfallbackexception', 'EncoderFallbackException')


class EncoderExceptionFallbackBuffer(EncoderFallbackBuffer):

    dotnet_name = "System.Text.EncoderExceptionFallbackBuffer"

    def __init__(self):
        pass

    def fallback(self, *args):
        if len(args) == 3:
            high, low, index = args
            if not 0xD800 <= ord(high) <= 0xDBFF:
                raise ArgumentOutOfRangeException("charUnknownHigh", "Valid values are between 55296 and 56319, inclusive.")
            if not 0xDC00 <= ord(low) <= 0xDFFF:
                raise ArgumentOutOfRangeException("charUnknownLow", "Valid values are between 56320 and 57343, inclusive.")
            raise EncoderFallbackException._of([ord(high), ord(low)], index)
        unknown, index = args
        raise EncoderFallbackException._of([ord(unknown)], index)

    def get_next_char(self):
        return "\x00"

    def move_previous(self):
        return False

    @property
    def remaining(self):
        return 0
