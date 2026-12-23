from __future__ import annotations
from dotnet.encoding.decoderfallbackbuffer import DecoderFallbackBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding.decoderfallbackexception import DecoderFallbackException
else:
    DecoderFallbackException = _lazy_import(globals(), 'DecoderFallbackException', 'dotnet.encoding.decoderfallbackexception', 'DecoderFallbackException')


class DecoderExceptionFallbackBuffer(DecoderFallbackBuffer):

    dotnet_name = "System.Text.DecoderExceptionFallbackBuffer"

    def __init__(self):
        pass

    def fallback(self, bytesUnknown, index):
        raise DecoderFallbackException._of(list(bytesUnknown), index)

    def get_next_char(self):
        return "\x00"

    def move_previous(self):
        return False

    @property
    def remaining(self):
        return 0
