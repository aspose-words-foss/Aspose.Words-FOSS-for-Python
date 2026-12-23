from __future__ import annotations
from collections import deque
from functools import cache

from dotnet.encoding._codepage import CodePageEncoding, _text
from dotnet.encoding._stream import hold
from dotnet.encoding.encoding import register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _data
    from dotnet.encoding._plain import recursive
    from dotnet.encoding._stream import begin
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import flushing
    from dotnet.encoding._stream import hold_units
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    recursive = _lazy_import(globals(), 'recursive', 'dotnet.encoding._plain', 'recursive')
    begin = _lazy_import(globals(), 'begin', 'dotnet.encoding._stream', 'begin')
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    flushing = _lazy_import(globals(), 'flushing', 'dotnet.encoding._stream', 'flushing')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')

ESCAPE = 0x1B
SHIFT_OUT = 0x0E
SHIFT_IN = 0x0F
ASCII = "ascii"
WIDE = "wide"
KANA = "kana"
NOOP = "noop"
INVALID = "invalid"
INCOMPLETE = "incomplete"


class Modes:

    def __init__(self, code_page):
        iso = _data.table(code_page)["iso"]
        modes = iso["modes"]
        self.single = self._row(modes["single"][""])
        self.kana = self._row(modes["kana"][""]) if "kana" in modes else None
        self.double = {int(lead, 16): self._row(row) for lead, row in modes["double"].items()}
        self.encode = {int(k, 16): v for k, v in iso["encode"].items()}

    @staticmethod
    def _row(row):
        return row["kinds"], [_text(v) for v in row["units"]]


@cache
def modes(code_page):
    return Modes(code_page)


def _jis_escape(seq):
    if len(seq) < 3:
        return INCOMPLETE
    if seq[1] == 0x28:
        if seq[2] in (0x42, 0x48, 0x4A):
            return ASCII
        if seq[2] == 0x49:
            return KANA
    elif seq[1] == 0x24:
        if seq[2] in (0x40, 0x42):
            return WIDE
        if len(seq) < 4:
            return INCOMPLETE
        if seq[2] == 0x28 and seq[3] == 0x44:
            return WIDE
    elif seq[1] == 0x26:
        if seq[2] == 0x40:
            return NOOP
    return INVALID


def _kr_escape(seq):
    if len(seq) < 4:
        return INCOMPLETE
    if seq[1] == 0x24 and seq[2] == 0x29 and seq[3] == 0x43:
        return NOOP
    return INVALID


class Iso2022Encoding(CodePageEncoding):

    def __init__(self, code_page):
        super().__init__(code_page)
        self._modes = modes(code_page) if self._kind == "iso2022" else None

    def _max_bytes(self, n):
        factor = self._encoder_factor()
        if self._code_page == 50225:
            return (n + 1) * factor * 3 + 5
        if self._code_page == 52936:
            return (n + 1) * factor * 4 + 2
        if self._code_page == 50222:
            return (n + 1) * factor * 5 + 4
        return (n + 1) * factor * 5 + 3

    def _max_chars(self, n):
        factor = self._decoder_factor()
        if self._code_page == 52936:
            return (n + 1) * factor
        return (n + 3) * factor

    def _decode_fast(self, data, start, end):
        return None

    def _encode_fast(self, text):
        return None

    def _decode(self, data, start, end, fallback, state=None):
        if self._code_page == 52936:
            return self._decode_hz(data, start, end, fallback, state)
        return self._decode_escaped(data, start, end, fallback, state)

    def _lookup(self, out, row, b, code, at, fallback):
        kinds, values = row
        if kinds[b] == "m":
            out.append(values[b])
        else:
            out.append(fallback(code, at, values[b]))

    def _decode_escaped(self, data, start, end, fallback, state=None):
        m = self._modes
        korean = self._code_page == 50225
        check = _kr_escape if korean else _jis_escape
        unknown = self._unknown_fit()
        saved = state.mode if state is not None else {}
        data, origin, i, end = begin(data, start, end, state)
        out = []
        mode = saved.get("mode", ASCII)
        shifted = saved.get("shifted", ASCII)
        queue = deque()
        while queue or i < end:
            if queue:
                ch = queue.popleft()
            else:
                ch = data[i]
                i += 1
            if ch == ESCAPE:
                seq = [ch]
                found = INCOMPLETE
                while found == INCOMPLETE and (queue or i < end):
                    if queue:
                        seq.append(queue.popleft())
                    else:
                        seq.append(data[i])
                        i += 1
                    found = check(seq)
                if found == INCOMPLETE and not flushing(state):
                    state.leftover = bytes(seq)
                    break
                if found in (ASCII, WIDE, KANA):
                    mode = shifted = found
                    continue
                if found == NOOP:
                    continue
                queue.extendleft(reversed(seq[1:]))
            if ch == SHIFT_OUT:
                if korean:
                    mode = WIDE
                else:
                    shifted = mode
                    mode = KANA
                continue
            if ch == SHIFT_IN:
                mode = ASCII if korean else shifted
                continue
            if mode == WIDE and not (korean and ch in (0x20, 0x09, 0x0A)):
                if not queue and i >= end:
                    if not flushing(state):
                        state.leftover = bytes((ch,))
                        break
                    out.append(fallback(bytes((ch,)), i - 1 - origin, unknown))
                    continue
                if queue:
                    trail = queue.popleft()
                else:
                    trail = data[i]
                    i += 1
                self._lookup(out, m.double[ch], trail, bytes((ch, trail)), i - 2 - origin, fallback)
                continue
            row = m.kana if mode == KANA else m.single
            self._lookup(out, row, ch, bytes((ch,)), i - 1 - origin, fallback)
        if state is not None:
            state.mode = {} if state.flush else {"mode": mode, "shifted": shifted}
        return "".join(out)

    def _unknown_fit(self):
        kinds, values = self._modes.single
        return next((values[b] for b in range(256) if kinds[b] == "u"), "?")

    def _decode_hz(self, data, start, end, fallback, state=None):
        m = self._modes
        saved = state.mode if state is not None else {}
        data, origin, i, end = begin(data, start, end, state)
        out = []
        wide = saved.get("wide", False)
        while i < end:
            ch = data[i]
            at = i - origin
            i += 1
            if ch == 0x7E:
                if i >= end:
                    if hold(state, data, i - 1, end):
                        break
                    out.append(fallback(bytes((ch,)), at))
                    break
                nxt = data[i]
                i += 1
                if nxt == 0x7E and not wide:
                    out.append("~")
                    continue
                if nxt == 0x7B:
                    wide = True
                    continue
                if nxt == 0x7D:
                    wide = False
                    continue
                if nxt == 0x0A:
                    continue
                i -= 1
                if not wide:
                    out.append("~")
                    continue
            if wide:
                if ch < 0x20:
                    self._lookup(out, m.single, ch, bytes((ch,)), at, fallback)
                    continue
                if i >= end:
                    if hold(state, data, i - 1, end):
                        break
                    out.append(fallback(bytes((ch,)), at))
                    break
                trail = data[i]
                i += 1
                self._lookup(out, m.double[ch], trail, bytes((ch, trail)), at, fallback)
                continue
            self._lookup(out, m.single, ch, bytes((ch,)), at, fallback)
        if state is not None:
            state.mode = {} if state.flush else {"wide": wide}
        return "".join(out)

    def _encode(self, units, start, end, fallback, state=None):
        saved = state.mode if state is not None else {}
        units, origin, i, end = begin_units(units, start, end, state)
        modes = {"mode": saved.get("mode", ASCII), "shifted": saved.get("shifted", ASCII),
                 "designated": saved.get("designated", False), "out": bytearray()}
        while i < end:
            u = units[i]
            code = self._modes.encode.get(u)
            if code is not None:
                self._put(modes, code)
                i += 1
                continue
            if 0xD800 <= u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                replacement = fallback(units[i:i + 2], i - origin, self._table.fit_pair)
                i += 2
            elif 0xD800 <= u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                break
            else:
                replacement = fallback([u], i - origin, self._table.fit.get(u, "?"))
                i += 1
            for r in replacement:
                code = self._modes.encode.get(r)
                if code is None:
                    raise recursive([r])
                self._put(modes, code)
        if flushing(state):
            self._finish(modes)
        if state is not None:
            state.mode = {} if state.flush else {k: v for k, v in modes.items() if k != "out"}
        return modes["out"]

    def _put(self, state, code):
        out = state["out"]
        cp = self._code_page
        if cp == 52936:
            if code > 0xFF:
                if state["mode"] != WIDE:
                    out += b"~{"
                    state["mode"] = WIDE
                out += bytes((code >> 8, code & 0xFF))
                return
            if state["mode"] != ASCII:
                out += b"~}"
                state["mode"] = ASCII
            if code == 0x7E:
                out.append(0x7E)
            out.append(code)
            return
        if cp == 50225:
            if code > 0xFF:
                if not state["designated"]:
                    out += bytes((ESCAPE, 0x24, 0x29, 0x43))
                    state["designated"] = True
                if state["mode"] != WIDE:
                    out.append(SHIFT_OUT)
                    state["mode"] = WIDE
                out += bytes((code >> 8, code & 0xFF))
                return
            if state["mode"] == WIDE:
                out.append(SHIFT_IN)
                state["mode"] = ASCII
            out.append(code)
            return
        if code >> 8 == 0x10:
            if state["mode"] != KANA:
                if cp == 50222:
                    out.append(SHIFT_OUT)
                    state["shifted"] = state["mode"]
                else:
                    out += bytes((ESCAPE, 0x28, 0x49))
                state["mode"] = KANA
            out.append(code & 0xFF)
            return
        if cp == 50222 and state["mode"] == KANA:
            out.append(SHIFT_IN)
            state["mode"] = state["shifted"]
        if code > 0xFF:
            if state["mode"] != WIDE:
                out += bytes((ESCAPE, 0x24, 0x42))
                state["mode"] = WIDE
            out += bytes((code >> 8, code & 0xFF))
            return
        if state["mode"] != ASCII:
            out += bytes((ESCAPE, 0x28, 0x42))
            state["mode"] = ASCII
        out.append(code)

    def _finish(self, state):
        out = state["out"]
        cp = self._code_page
        if state["mode"] == ASCII:
            return
        if cp == 52936:
            out += b"~}"
        elif cp == 50225:
            out.append(SHIFT_IN)
        else:
            if cp == 50222 and state["mode"] == KANA:
                out.append(SHIFT_IN)
                state["mode"] = state["shifted"]
            if state["mode"] != ASCII:
                out += bytes((ESCAPE, 0x28, 0x42))


register("iso2022", Iso2022Encoding._make)
