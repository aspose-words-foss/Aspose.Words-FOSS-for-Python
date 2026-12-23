from __future__ import annotations
from dotnet.encoding._plain import refuse
from dotnet.encoding.encoding import Encoding, register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import hold_units
    from dotnet.encoding.decoderreplacementfallback import DecoderReplacementFallback
    from dotnet.encoding.encoderreplacementfallback import EncoderReplacementFallback
else:
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')
    DecoderReplacementFallback = _lazy_import(globals(), 'DecoderReplacementFallback', 'dotnet.encoding.decoderreplacementfallback', 'DecoderReplacementFallback')
    EncoderReplacementFallback = _lazy_import(globals(), 'EncoderReplacementFallback', 'dotnet.encoding.encoderreplacementfallback', 'EncoderReplacementFallback')

CODE_PAGE = 20127


class ASCIIEncoding(Encoding):

    dotnet_name = "System.Text.ASCIIEncoding"

    def __init__(self):
        super().__init__()
        self._setup(CODE_PAGE, "ascii", EncoderReplacementFallback("?"), DecoderReplacementFallback("?"))

    @classmethod
    def _make(cls, code_page):
        made = cls()
        made._sealed = True
        return made

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor()

    def _max_chars(self, n):
        return n * self._decoder_factor()

    def _decode_fast(self, data, start, end):
        part = bytes(data[start:end])
        return part.decode() if part.isascii() else None

    def _encode_fast(self, text):
        return text.encode() if text.isascii() else None

    def _decode(self, data, start, end, fallback, state=None):
        out = []
        for i in range(start, end):
            b = data[i]
            out.append(chr(b) if b < 0x80 else fallback(data[i:i + 1], i - start))
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        out = bytearray()
        while i < end:
            u = units[i]
            if u < 0x80:
                out.append(u)
                i += 1
                continue
            if 0xD800 <= u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                replacement = fallback(units[i:i + 2], i - origin)
                i += 2
            elif (0xD800 <= u <= 0xDBFF and i + 1 == end and not _simple(fallback)
                  and hold_units(state, units, i, end)):
                break
            else:
                replacement = fallback([u], i - origin)
                i += 1
            out += self._encode(replacement, 0, len(replacement), refuse)
        return out



def _simple(fallback):
    chosen = getattr(fallback, "fallback", None)
    return isinstance(chosen, EncoderReplacementFallback) and chosen.max_char_count == 1


register("ascii", ASCIIEncoding._make)
