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

LITTLE = 1200
BIG = 1201
REPLACEMENT = "\N{REPLACEMENT CHARACTER}"


class UnicodeEncoding(Encoding):

    dotnet_name = "System.Text.UnicodeEncoding"
    _family = "utf16"

    def __init__(self, bigEndian=False, byteOrderMark=True, throwOnInvalidBytes=False):
        super().__init__()
        if throwOnInvalidBytes:
            fallbacks = EncoderFallback.exception_fallback, DecoderFallback.exception_fallback
        else:
            fallbacks = EncoderReplacementFallback(REPLACEMENT), DecoderReplacementFallback(REPLACEMENT)
        self._setup(BIG if bigEndian else LITTLE, "utf16", *fallbacks)
        self._big = bool(bigEndian)
        self._bom = bool(byteOrderMark)
        self._codec = "utf-16-be" if bigEndian else "utf-16-le"

    @classmethod
    def _make(cls, code_page):
        return cls(code_page == BIG, True)

    def get_preamble(self):
        if not self._bom:
            return []
        return [0xFE, 0xFF] if self._big else [0xFF, 0xFE]

    def _identity(self):
        return (self._code_page, self._bom)

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor() * 2

    def _max_chars(self, n):
        return ((n >> 1) + (n & 1) + 1) * self._decoder_factor()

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

    def _unit(self, data, i):
        return (data[i] << 8 | data[i + 1]) if self._big else (data[i + 1] << 8 | data[i])

    def _decode(self, data, start, end, fallback, state=None):
        data, origin, i, end = begin(data, start, end, state)
        out = []
        high = None
        while i + 1 < end:
            u = self._unit(data, i)
            i += 2
            if high is not None:
                if 0xDC00 <= u <= 0xDFFF:
                    out.append(chr(0x10000 + ((high - 0xD800) << 10) + u - 0xDC00))
                    high = None
                    continue
                out.append(fallback(data[i - 4:i - 2], i - 2 - origin))
                high = None
            if 0xD800 <= u <= 0xDBFF:
                high = u
            elif 0xDC00 <= u <= 0xDFFF:
                out.append(fallback(data[i - 2:i], i - 2 - origin))
            else:
                out.append(chr(u))
        if high is not None and hold(state, data, i - 2, end):
            return "".join(out)
        if high is not None:
            position = end if i < end else i
            out.append(fallback(data[i - 2:i], position - 2 - origin))
        if i < end and not hold(state, data, i, end):
            out.append(fallback(data[i:end], i - origin))
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        out = bytearray()
        while i < end:
            u = units[i]
            if 0xD800 <= u <= 0xDFFF:
                if u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                    out += self._pack(u) + self._pack(units[i + 1])
                    i += 2
                    continue
                if u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                    break
                replacement = fallback([u], i - origin, REPLACEMENT)
                out += self._encode(replacement, 0, len(replacement), refuse)
            else:
                out += self._pack(u)
            i += 1
        return out

    def _pack(self, u):
        return bytes((u >> 8, u & 0xFF)) if self._big else bytes((u & 0xFF, u >> 8))


register("utf16", UnicodeEncoding._make)
