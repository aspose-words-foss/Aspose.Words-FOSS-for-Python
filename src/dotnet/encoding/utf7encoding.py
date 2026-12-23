from __future__ import annotations
from dotnet.encoding.encoding import Encoding, register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding._fallbacks import Utf7DecoderFallback
    from dotnet.encoding._stream import flushing
    from dotnet.encoding.encoderreplacementfallback import EncoderReplacementFallback
else:
    Utf7DecoderFallback = _lazy_import(globals(), 'Utf7DecoderFallback', 'dotnet.encoding._fallbacks', 'Utf7DecoderFallback')
    flushing = _lazy_import(globals(), 'flushing', 'dotnet.encoding._stream', 'flushing')
    EncoderReplacementFallback = _lazy_import(globals(), 'EncoderReplacementFallback', 'dotnet.encoding.encoderreplacementfallback', 'EncoderReplacementFallback')

CODE_PAGE = 65000
BASE64 = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
DIRECT = b"\t\n\r '(),-./0123456789:?ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
OPTIONAL = b"!\"#$%&*;<=>@[]^_`{|}"
VALUES = {b: i for i, b in enumerate(BASE64)}


class UTF7Encoding(Encoding):

    dotnet_name = "System.Text.UTF7Encoding"
    _family = "utf7"

    def __init__(self, allowOptionals=False):
        super().__init__()
        self._setup(CODE_PAGE, "utf7", EncoderReplacementFallback(""), Utf7DecoderFallback())
        self._allow = bool(allowOptionals)
        self._direct = frozenset(DIRECT + OPTIONAL) if allowOptionals else frozenset(DIRECT)

    @classmethod
    def _make(cls, code_page):
        return cls()

    def _identity(self):
        return (CODE_PAGE, self._allow)

    def _max_bytes(self, n):
        return n * 3 + 2

    def _max_chars(self, n):
        return n if n else 1

    def _decoder_has_state(self, state):
        return state.mode.get("count", -1) != -1

    def _decode(self, data, start, end, fallback, state=None):
        mode = state.mode if state is not None else {}
        out = []
        bits = mode.get("bits", 0)
        count = mode.get("count", -1)
        first = mode.get("first", False)
        for i in range(start, end):
            b = data[i]
            if count >= 0:
                value = VALUES.get(b) if b < 0x80 else None
                if value is not None:
                    first = False
                    bits = (bits << 6) | value
                    count += 6
                    if count >= 16:
                        out.append(chr((bits >> (count - 16)) & 0xFFFF))
                        count -= 16
                    bits &= (1 << max(count, 0)) - 1
                    continue
                count = -1
                if b != 0x2D:
                    out.append(fallback(data[i:i + 1], i - start))
                    continue
                if first:
                    out.append("+")
                continue
            if b == 0x2B:
                count = 0
                first = True
                bits = 0
                continue
            if b >= 0x80:
                out.append(fallback(data[i:i + 1], i - start))
                continue
            out.append(chr(b))
        if state is not None:
            state.mode = {} if state.flush else {"bits": bits, "count": count, "first": first}
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        mode = state.mode if state is not None else {}
        out = bytearray()
        bits = mode.get("bits", 0)
        count = mode.get("count", -1)
        for i in range(start, end):
            u = units[i]
            if u < 0x80 and u in self._direct:
                if count >= 0:
                    if count > 0:
                        out.append(BASE64[(bits << (6 - count)) & 0x3F])
                        count = 0
                    out.append(0x2D)
                    count = -1
                out.append(u)
            elif count < 0 and u == 0x2B:
                out += b"+-"
            else:
                if count < 0:
                    out.append(0x2B)
                    count = 0
                bits = (bits << 16) | u
                count += 16
                while count >= 6:
                    count -= 6
                    out.append(BASE64[(bits >> count) & 0x3F])
                bits &= (1 << count) - 1
        if flushing(state) and count >= 0:
            if count > 0:
                out.append(BASE64[(bits << (6 - count)) & 0x3F])
            out.append(0x2D)
            count = -1
            bits = 0
        if state is not None:
            state.mode = {} if state.flush else {"bits": bits, "count": count}
        return out



register("utf7", UTF7Encoding._make)
