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

CODE_PAGE = 65001
REPLACEMENT = "\N{REPLACEMENT CHARACTER}"
SECOND = {0xE0: (0xA0, 0xBF), 0xED: (0x80, 0x9F), 0xF0: (0x90, 0xBF), 0xF4: (0x80, 0x8F)}


class UTF8Encoding(Encoding):

    dotnet_name = "System.Text.UTF8Encoding"
    _family = "utf8"

    def __init__(self, encoderShouldEmitUTF8Identifier=False, throwOnInvalidBytes=False):
        super().__init__()
        if throwOnInvalidBytes:
            fallbacks = EncoderFallback.exception_fallback, DecoderFallback.exception_fallback
        else:
            fallbacks = EncoderReplacementFallback(REPLACEMENT), DecoderReplacementFallback(REPLACEMENT)
        self._setup(CODE_PAGE, "utf8", *fallbacks)
        self._emit = bool(encoderShouldEmitUTF8Identifier)

    @classmethod
    def _make(cls, code_page):
        made = cls(code_page == CODE_PAGE)
        made._sealed = True
        return made

    def get_preamble(self):
        return [0xEF, 0xBB, 0xBF] if self._emit else []

    def _identity(self):
        return (CODE_PAGE, self._emit)

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor() * 3

    def _max_chars(self, n):
        return (n + 1) * self._decoder_factor()

    def _decode_fast(self, data, start, end):
        try:
            return bytes(data[start:end]).decode()
        except UnicodeDecodeError:
            return None

    def _encode_fast(self, text):
        try:
            return text.encode()
        except UnicodeEncodeError:
            return None

    def _overflow_state(self, state, data, room):
        if not state.leftover:
            return state
        combined = (state.leftover + data)[:4]
        b = combined[0]
        if 0xC2 <= b <= 0xDF:
            need = 1
        elif 0xE0 <= b <= 0xEF:
            need = 2
        elif 0xF0 <= b <= 0xF4:
            need = 3
        else:
            need = 0
        low, high = SECOND.get(b, (0x80, 0xBF))
        j = 1
        while need and j < len(combined) and low <= combined[j] <= high:
            j += 1
            need -= 1
            low, high = 0x80, 0xBF
        if need and j >= len(combined):
            return state
        if need or not 0xC2 <= b <= 0xF4:
            size = self.decoder_fallback.max_char_count
        else:
            size = 2 if b >= 0xF0 else 1
        if size > room:
            return state
        cleared = state.copy()
        cleared.leftover = b""
        return cleared

    def _decode(self, data, start, end, fallback, state=None):
        data, origin, i, end = begin(data, start, end, state)
        out = []
        while i < end:
            b = data[i]
            if b < 0x80:
                out.append(chr(b))
                i += 1
                continue
            if 0xC2 <= b <= 0xDF:
                need, value = 1, b & 0x1F
            elif 0xE0 <= b <= 0xEF:
                need, value = 2, b & 0x0F
            elif 0xF0 <= b <= 0xF4:
                need, value = 3, b & 0x07
            else:
                out.append(fallback(data[i:i + 1], i - origin))
                i += 1
                continue
            low, high = SECOND.get(b, (0x80, 0xBF))
            j = i + 1
            while need and j < end and low <= data[j] <= high:
                value = (value << 6) | (data[j] & 0x3F)
                j += 1
                need -= 1
                low, high = 0x80, 0xBF
            if need and j >= end and hold(state, data, i, end):
                break
            if need:
                out.append(fallback(data[i:j], i - origin))
            else:
                out.append(chr(value))
            i = j
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        out = bytearray()
        while i < end:
            u = units[i]
            if 0xD800 <= u <= 0xDFFF:
                if u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                    point = 0x10000 + ((u - 0xD800) << 10) + units[i + 1] - 0xDC00
                    out += bytes((0xF0 | point >> 18, 0x80 | point >> 12 & 0x3F, 0x80 | point >> 6 & 0x3F,
                                  0x80 | point & 0x3F))
                    i += 2
                    continue
                if u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                    break
                replacement = fallback([u], i - origin, REPLACEMENT)
                out += self._encode(replacement, 0, len(replacement), refuse)
            elif u < 0x80:
                out.append(u)
            elif u < 0x800:
                out += bytes((0xC0 | u >> 6, 0x80 | u & 0x3F))
            else:
                out += bytes((0xE0 | u >> 12, 0x80 | u >> 6 & 0x3F, 0x80 | u & 0x3F))
            i += 1
        return out



register("utf8", UTF8Encoding._make)
