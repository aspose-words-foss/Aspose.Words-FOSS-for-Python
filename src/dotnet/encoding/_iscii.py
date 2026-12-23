from __future__ import annotations
from functools import cache

from dotnet.encoding._codepage import CodePageEncoding, _text
from dotnet.encoding.encoding import register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _data
    from dotnet.encoding._plain import recursive
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import flushing
    from dotnet.encoding._stream import hold_units
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    recursive = _lazy_import(globals(), 'recursive', 'dotnet.encoding._plain', 'recursive')
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    flushing = _lazy_import(globals(), 'flushing', 'dotnet.encoding._stream', 'flushing')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')

FIRST = 0xA0
ATR = 0xEF
VIRAMA = 0xE8
NUKTA = 0xE9
ZWNJ = 0x200C
ZWJ = 0x200D
ANUDATTA = "\N{DEVANAGARI STRESS SIGN ANUDATTA}"
ABBREVIATION = "\N{DEVANAGARI ABBREVIATION SIGN}"
DEVANAGARI = 2
PUNJABI = 11
PLAIN = "plain"
UNKNOWN = "unknown"
PENDING = "pending"
EXTENDED = "extended"
HALANT = "halant"


class Scripts:

    def __init__(self, code_page):
        iscii = _data.table(code_page)["iscii"]
        self.decode = {int(s): self._script(row) for s, row in iscii["scripts"].items()}
        self.encode = {int(k, 16): (v[0], bytes.fromhex(v[1])) for k, v in iscii["encode"].items()}

    @staticmethod
    def _script(row):
        out = []
        for k in range(256 - FIRST):
            b = FIRST + k
            alone = row["alone"][k]
            alone = None if alone is None else _text(alone)
            nukta = _text(row["nukta"][k])
            if alone is None and _text(row["b8"][k]) == ANUDATTA:
                out.append((EXTENDED, "", ""))
            elif alone is None:
                out.append((UNKNOWN, "", ""))
            elif b == VIRAMA:
                out.append((HALANT, alone, ""))
            elif b == NUKTA:
                out.append((PLAIN, alone, ""))
            elif len(nukta) == 1:
                out.append((PENDING, alone, nukta))
            else:
                out.append((PLAIN, alone, ""))
        return out


@cache
def scripts(code_page):
    return Scripts(code_page)


class IsciiEncoding(CodePageEncoding):

    def __init__(self, code_page):
        super().__init__(code_page)
        self._scripts = scripts(code_page)
        self._default = code_page - 57000

    def _max_bytes(self, n):
        return (n + 1) * self._encoder_factor() * 4

    def _max_chars(self, n):
        return (n + 1) * self._decoder_factor()

    def _decode_fast(self, data, start, end):
        return None

    def _encode_fast(self, text):
        return None

    def _decode(self, data, start, end, fallback, state=None):
        saved = state.mode if state is not None else {}
        out = []
        table = self._scripts.decode[saved.get("script", self._default)]
        script = saved.get("script", self._default)
        atr = saved.get("atr", False)
        halant = saved.get("halant", False)
        extended = saved.get("extended", False)
        pending = saved.get("pending")
        i = start
        while i < end:
            b = data[i]
            i += 1
            if atr:
                atr = False
                if 0x40 <= b <= 0x40 | PUNJABI:
                    script = b & 0xF
                    script = script if script >= DEVANAGARI else self._default
                    table = self._scripts.decode[script]
                    continue
                out.append(fallback(bytes((ATR,)), i - 1 - start))
            elif halant:
                halant = False
                if b == VIRAMA:
                    out.append(chr(ZWNJ))
                    continue
                if b == NUKTA:
                    out.append(chr(ZWJ))
                    continue
            elif extended:
                extended = False
                if b == 0xB8:
                    out.append(ANUDATTA)
                    continue
                if b == 0xBF:
                    out.append(ABBREVIATION)
                    continue
                out.append(fallback(bytes((0xF0,)), i - 1 - start))
            elif pending is not None:
                alone, combined = pending
                pending = None
                if b == NUKTA:
                    out.append(combined)
                    continue
                out.append(alone)
            if b < FIRST:
                out.append(chr(b))
                continue
            if b == ATR:
                atr = True
                continue
            kind, alone, combined = table[b - FIRST]
            if kind == PLAIN:
                out.append(alone)
            elif kind == UNKNOWN:
                out.append(fallback(bytes((b,)), i - 1 - start))
            elif kind == HALANT:
                out.append(alone)
                halant = True
            elif kind == PENDING:
                pending = (alone, combined)
            else:
                extended = True
        if not flushing(state):
            state.mode = {"script": script, "atr": atr, "halant": halant, "extended": extended,
                          "pending": pending}
            return "".join(out)
        if atr:
            out.append(fallback(bytes((ATR,)), i - 1 - start))
        elif extended:
            out.append(fallback(bytes((0xF0,)), i - 1 - start))
        elif pending is not None:
            out.append(pending[0])
        if state is not None:
            state.mode = {}
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        saved = state.mode if state is not None else {}
        units, origin, i, end = begin_units(units, start, end, state)
        modes = {"script": saved.get("script", self._default), "halant": saved.get("halant", False),
                 "out": bytearray()}
        while i < end:
            u = units[i]
            if self._put(modes, u):
                i += 1
                continue
            if 0xD800 <= u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                replacement = fallback(units[i:i + 2], i - origin)
                i += 2
            elif 0xD800 <= u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                break
            else:
                replacement = fallback([u], i - origin)
                i += 1
            modes["halant"] = False
            for r in replacement:
                if not self._put(modes, r):
                    raise recursive([r])
        if flushing(state) and modes["script"] != self._default:
            modes["out"] += bytes((ATR, 0x40 | self._default))
            modes["script"] = self._default
        if state is not None:
            state.mode = {} if state.flush else {"script": modes["script"], "halant": modes["halant"]}
        return modes["out"]

    def _put(self, state, u):
        out = state["out"]
        if u < FIRST:
            out.append(u)
            state["halant"] = False
            return True
        found = self._scripts.encode.get(u)
        if found is None:
            if state["halant"] and u in (ZWNJ, ZWJ):
                out.append(VIRAMA if u == ZWNJ else NUKTA)
                state["halant"] = False
                return True
            return False
        script, codes = found
        if script != state["script"]:
            out += bytes((ATR, 0x40 | script))
            state["script"] = script
        out += codes
        state["halant"] = codes[0] == VIRAMA
        return True


register("iscii", IsciiEncoding._make)
