from __future__ import annotations
from dotnet.encoding._fallbacks import Latin1BestFitFallback
from dotnet.encoding._plain import refuse
from dotnet.encoding.encoding import Encoding, register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _data
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import hold_units
    from dotnet.encoding._text import text_of_units
    from dotnet.encoding.decoderreplacementfallback import DecoderReplacementFallback
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')
    text_of_units = _lazy_import(globals(), 'text_of_units', 'dotnet.encoding._text', 'text_of_units')
    DecoderReplacementFallback = _lazy_import(globals(), 'DecoderReplacementFallback', 'dotnet.encoding.decoderreplacementfallback', 'DecoderReplacementFallback')

CODE_PAGE = 28591


def _fit():
    table = _data.table(CODE_PAGE)
    fit = {int(k, 16): text_of_units(v if isinstance(v, list) else [v]) for k, v in table["fit"].items()}
    return fit, text_of_units(table["fitPair"])


class Latin1Encoding(Encoding):

    dotnet_name = "System.Text.Latin1Encoding"

    def __init__(self):
        super().__init__()
        self._fit, self._fit_pair = _fit()
        self._setup(CODE_PAGE, "latin1", Latin1BestFitFallback(self._fit), DecoderReplacementFallback("?"))

    @classmethod
    def _make(cls, code_page):
        made = cls()
        made._sealed = True
        return made

    def _held_count(self, state):
        return len(state.units) if type(self._encoder_fallback) is Latin1BestFitFallback else 0

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor()

    def _max_chars(self, n):
        return n * self._decoder_factor()

    def _decode_fast(self, data, start, end):
        return bytes(data[start:end]).decode("latin-1")

    def _encode_fast(self, text):
        try:
            return text.encode("latin-1")
        except UnicodeEncodeError:
            return None

    def _decode(self, data, start, end, fallback, state=None):
        return bytes(data[start:end]).decode("latin-1")

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        out = bytearray()
        while i < end:
            u = units[i]
            if u <= 0xFF:
                out.append(u)
                i += 1
                continue
            if 0xD800 <= u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                replacement = fallback(units[i:i + 2], i - origin, self._fit_pair)
                i += 2
            elif 0xD800 <= u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                break
            else:
                replacement = fallback([u], i - origin, self._fit.get(u, "?"))
                i += 1
            out += self._encode(replacement, 0, len(replacement), refuse)
        return out



register("latin1", Latin1Encoding._make)
