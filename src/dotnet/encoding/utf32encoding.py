from __future__ import annotations
from dotnet.encoding._plain import refuse
from dotnet.encoding._stream import hold
from dotnet.encoding.encoding import Encoding, register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding._stream import begin
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import hold_units
    from dotnet.encoding.decoderfallback import DecoderFallback
    from dotnet.encoding.decoderreplacementfallback import DecoderReplacementFallback
    from dotnet.encoding.encoderfallback import EncoderFallback
    from dotnet.encoding.encoderreplacementfallback import EncoderReplacementFallback
else:
    begin = _lazy_import(globals(), 'begin', 'dotnet.encoding._stream', 'begin')
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')
    DecoderFallback = _lazy_import(globals(), 'DecoderFallback', 'dotnet.encoding.decoderfallback', 'DecoderFallback')
    DecoderReplacementFallback = _lazy_import(globals(), 'DecoderReplacementFallback', 'dotnet.encoding.decoderreplacementfallback', 'DecoderReplacementFallback')
    EncoderFallback = _lazy_import(globals(), 'EncoderFallback', 'dotnet.encoding.encoderfallback', 'EncoderFallback')
    EncoderReplacementFallback = _lazy_import(globals(), 'EncoderReplacementFallback', 'dotnet.encoding.encoderreplacementfallback', 'EncoderReplacementFallback')

LITTLE = 12000
BIG = 12001
REPLACEMENT = "\N{REPLACEMENT CHARACTER}"


class UTF32Encoding(Encoding):

    dotnet_name = "System.Text.UTF32Encoding"
    _family = "utf32"

    def __init__(self, bigEndian=False, byteOrderMark=True, throwOnInvalidCharacters=False):
        super().__init__()
        if throwOnInvalidCharacters:
            fallbacks = EncoderFallback.exception_fallback, DecoderFallback.exception_fallback
        else:
            fallbacks = EncoderReplacementFallback(REPLACEMENT), DecoderReplacementFallback(REPLACEMENT)
        self._setup(BIG if bigEndian else LITTLE, "utf32", *fallbacks)
        self._big = bool(bigEndian)
        self._bom = bool(byteOrderMark)
        self._codec = "utf-32-be" if bigEndian else "utf-32-le"

    @classmethod
    def _make(cls, code_page):
        return cls(code_page == BIG, True)

    def get_preamble(self):
        if not self._bom:
            return []
        return [0, 0, 0xFE, 0xFF] if self._big else [0xFF, 0xFE, 0, 0]

    def _identity(self):
        return (self._code_page, self._bom)

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor() * 4

    def _max_chars(self, n):
        count = n // 2 + 2
        if self._decoder_factor() > 2:
            count = count * self._decoder_factor() // 2
        return count

    def _decode_fast(self, data, start, end):
        try:
            return bytes(data[start:end]).decode(self._codec)
        except UnicodeDecodeError:
            return None

    def _encode_fast(self, text):
        try:
            return text.encode(self._codec)
        except UnicodeEncodeError:
            return None

    def _decode(self, data, start, end, fallback, state=None):
        data, origin, i, end = begin(data, start, end, state)
        out = []
        while i + 3 < end:
            part = data[i:i + 4]
            point = int.from_bytes(part, "big" if self._big else "little")
            if point > 0x10FFFF or 0xD800 <= point <= 0xDFFF:
                out.append(fallback(part, i - origin))
            else:
                out.append(chr(point))
            i += 4
        if i < end and not hold(state, data, i, end):
            out.append(fallback(data[i:end], i - origin))
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        out = bytearray()
        order = "big" if self._big else "little"
        while i < end:
            u = units[i]
            if 0xD800 <= u <= 0xDFFF:
                if u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                    out += (0x10000 + ((u - 0xD800) << 10) + units[i + 1] - 0xDC00).to_bytes(4, order)
                    i += 2
                    continue
                if u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                    break
                replacement = fallback([u], i - origin, REPLACEMENT)
                out += self._encode(replacement, 0, len(replacement), refuse)
            else:
                out += u.to_bytes(4, order)
            i += 1
        return out



register("utf32", UTF32Encoding._make)
