from __future__ import annotations
from dotnet.encoding._shared import provide
from dotnet.encoding.decoderfallback import DecoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding.decoderexceptionfallbackbuffer import DecoderExceptionFallbackBuffer
    from dotnet.encoding.decoderfallbackexception import DecoderFallbackException
else:
    DecoderExceptionFallbackBuffer = _lazy_import(globals(), 'DecoderExceptionFallbackBuffer', 'dotnet.encoding.decoderexceptionfallbackbuffer', 'DecoderExceptionFallbackBuffer')
    DecoderFallbackException = _lazy_import(globals(), 'DecoderFallbackException', 'dotnet.encoding.decoderfallbackexception', 'DecoderFallbackException')


class DecoderExceptionFallback(DecoderFallback):

    dotnet_name = "System.Text.DecoderExceptionFallback"

    def __init__(self):
        pass

    def create_fallback_buffer(self):
        return DecoderExceptionFallbackBuffer()

    @property
    def max_char_count(self):
        return 0

    def equals(self, value):
        return isinstance(value, DecoderExceptionFallback)

    def get_hash_code(self):
        return 879

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _decode_unknown(self, unknown, index, fit):
        raise DecoderFallbackException._of(list(unknown), index)


provide("DecoderFallback.ExceptionFallback", DecoderExceptionFallback)
