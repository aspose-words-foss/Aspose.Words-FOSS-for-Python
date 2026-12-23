from __future__ import annotations
from dotnet.encoding._shared import provide
from dotnet.encoding.encoderfallback import EncoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding.encoderexceptionfallbackbuffer import EncoderExceptionFallbackBuffer
    from dotnet.encoding.encoderfallbackexception import EncoderFallbackException
else:
    EncoderExceptionFallbackBuffer = _lazy_import(globals(), 'EncoderExceptionFallbackBuffer', 'dotnet.encoding.encoderexceptionfallbackbuffer', 'EncoderExceptionFallbackBuffer')
    EncoderFallbackException = _lazy_import(globals(), 'EncoderFallbackException', 'dotnet.encoding.encoderfallbackexception', 'EncoderFallbackException')


class EncoderExceptionFallback(EncoderFallback):

    dotnet_name = "System.Text.EncoderExceptionFallback"

    def __init__(self):
        pass

    def create_fallback_buffer(self):
        return EncoderExceptionFallbackBuffer()

    @property
    def max_char_count(self):
        return 0

    def equals(self, value):
        return isinstance(value, EncoderExceptionFallback)

    def get_hash_code(self):
        return 654

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _encode_unknown(self, units, index, fit):
        raise EncoderFallbackException._of(units, index)


provide("EncoderFallback.ExceptionFallback", EncoderExceptionFallback)
