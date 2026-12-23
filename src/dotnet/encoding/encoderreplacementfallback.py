from __future__ import annotations
from dotnet.encoding._replacement import checked
from dotnet.encoding._shared import provide
from dotnet.encoding.encoderfallback import EncoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding.encoderreplacementfallbackbuffer import EncoderReplacementFallbackBuffer
else:
    EncoderReplacementFallbackBuffer = _lazy_import(globals(), 'EncoderReplacementFallbackBuffer', 'dotnet.encoding.encoderreplacementfallbackbuffer', 'EncoderReplacementFallbackBuffer')


class EncoderReplacementFallback(EncoderFallback):

    dotnet_name = "System.Text.EncoderReplacementFallback"

    def __init__(self, replacement="?"):
        self._default_string, self._units = checked(replacement)

    @property
    def default_string(self):
        return self._default_string

    def create_fallback_buffer(self):
        return EncoderReplacementFallbackBuffer(self)

    @property
    def max_char_count(self):
        return len(self._units)

    def equals(self, value):
        return isinstance(value, EncoderReplacementFallback) and value._units == self._units

    def get_hash_code(self):
        return hash(("EncoderReplacementFallback", tuple(self._units))) & 0x7FFFFFFF

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _encode_unknown(self, units, index, fit):
        return self._units * len(units)


provide("EncoderFallback.ReplacementFallback", EncoderReplacementFallback)
