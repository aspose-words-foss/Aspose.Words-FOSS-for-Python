from __future__ import annotations
from dotnet.encoding._replacement import checked
from dotnet.encoding._shared import provide
from dotnet.encoding.decoderfallback import DecoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding._text import text_of_units
    from dotnet.encoding.decoderreplacementfallbackbuffer import DecoderReplacementFallbackBuffer
else:
    text_of_units = _lazy_import(globals(), 'text_of_units', 'dotnet.encoding._text', 'text_of_units')
    DecoderReplacementFallbackBuffer = _lazy_import(globals(), 'DecoderReplacementFallbackBuffer', 'dotnet.encoding.decoderreplacementfallbackbuffer', 'DecoderReplacementFallbackBuffer')


class DecoderReplacementFallback(DecoderFallback):

    dotnet_name = "System.Text.DecoderReplacementFallback"

    def __init__(self, replacement="?"):
        self._default_string, self._units = checked(replacement)
        self._text = text_of_units(self._units)

    @property
    def default_string(self):
        return self._default_string

    def create_fallback_buffer(self):
        return DecoderReplacementFallbackBuffer(self)

    @property
    def max_char_count(self):
        return len(self._units)

    def equals(self, value):
        return isinstance(value, DecoderReplacementFallback) and value._units == self._units

    def get_hash_code(self):
        return hash(("DecoderReplacementFallback", tuple(self._units))) & 0x7FFFFFFF

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _decode_unknown(self, unknown, index, fit):
        return self._text


provide("DecoderFallback.ReplacementFallback", DecoderReplacementFallback)
