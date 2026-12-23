from __future__ import annotations
from functools import cache

from dotnet.encoding._fallbacks import BestFitDecoderFallback, BestFitEncoderFallback
from dotnet.encoding._stream import hold
from dotnet.encoding.encoding import Encoding, register
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _data
    from dotnet.encoding._plain import recursive
    from dotnet.encoding._stream import begin
    from dotnet.encoding._stream import begin_units
    from dotnet.encoding._stream import hold_units
    from dotnet.encoding._text import text_of_units
    from dotnet.encoding.encoding import default_fallbacks
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    recursive = _lazy_import(globals(), 'recursive', 'dotnet.encoding._plain', 'recursive')
    begin = _lazy_import(globals(), 'begin', 'dotnet.encoding._stream', 'begin')
    begin_units = _lazy_import(globals(), 'begin_units', 'dotnet.encoding._stream', 'begin_units')
    hold_units = _lazy_import(globals(), 'hold_units', 'dotnet.encoding._stream', 'hold_units')
    text_of_units = _lazy_import(globals(), 'text_of_units', 'dotnet.encoding._text', 'text_of_units')
    default_fallbacks = _lazy_import(globals(), 'default_fallbacks', 'dotnet.encoding.encoding', 'default_fallbacks')

SUPPLEMENTARY = 189000


def _text(value):
    return text_of_units(value if isinstance(value, list) else [value])


class Table:

    def __init__(self, code_page):
        raw = _data.table(code_page) or {}
        self.nodes = {}
        inverse = {}
        rows = raw.get("nodes", {})
        for key in sorted(rows, key=lambda k: (len(k), k)):
            node = rows[key]
            prefix = bytes.fromhex(key)
            kinds = node["kinds"]
            values = [_text(v) if kinds[b] != "p" else "" for b, v in enumerate(node["units"])]
            end = node.get("end")
            self.nodes[prefix] = (kinds, values, (end[0], _text(end[1])) if end else None)
            for b, unit in enumerate(node["units"]):
                if kinds[b] == "m" and isinstance(unit, int):
                    inverse.setdefault(unit, prefix + bytes((b,)))
        self.ranges = [tuple(r) for r in raw.get("ranges", ())]
        for linear, first, count in self.ranges:
            for k in range(count):
                inverse.setdefault(first + k, four(linear + k))
        for key, value in raw.get("extra", {}).items():
            if value is None:
                inverse.pop(int(key, 16), None)
            else:
                inverse[int(key, 16)] = bytes.fromhex(value)
        self.inverse = inverse
        self.fit = {int(k, 16): _text(v) for k, v in raw.get("fit", {}).items()}
        self.fit_pair = _text(raw.get("fitPair") or [0x3F, 0x3F])
        self.unknown = [tuple(r) for r in raw.get("unknown", ())]
        self.root = self.nodes.get(b"")


def four(linear):
    d = linear % 10
    linear //= 10
    c = linear % 126
    linear //= 126
    b = linear % 10
    a = linear // 10
    return bytes((a + 0x81, b + 0x30, c + 0x81, d + 0x30))


def linear_of(b):
    return (((b[0] - 0x81) * 10 + (b[1] - 0x30)) * 126 + (b[2] - 0x81)) * 10 + (b[3] - 0x30)


@cache
def table(code_page):
    return Table(code_page)


class _EncodeMap(dict):

    def __init__(self, encoding):
        super().__init__()
        self._encoding = encoding

    def __missing__(self, key):
        t = self._encoding._table
        if key > 0xFFFF:
            replacement = t.fit_pair
        else:
            found = t.inverse.get(key)
            if found is not None:
                self[key] = found.decode("latin-1")
                return self[key]
            replacement = t.fit.get(key, "?")
        value = "".join(t.inverse[ord(c)].decode("latin-1") for c in replacement)
        self[key] = value
        return value


class CodePageEncoding(Encoding):

    dotnet_name = "System.Text.EncodingNLS"

    def __init__(self, code_page):
        super().__init__()
        kind = _data.page(code_page)["kind"]
        self._table = table(code_page)
        self._setup(code_page, kind, *default_fallbacks(code_page, self._table.fit))
        self._encode_map = None
        self._decode_map = None

    @classmethod
    def _make(cls, code_page):
        return cls(code_page)

    def clone(self):
        other = super().clone()
        return other

    def _max_bytes(self, n):
        factor = self._encoder_factor()
        if self._kind == "sbcs":
            return (n + 1) * factor
        if self._kind == "gb18030":
            return (n + 1) * factor * 4
        return (n + 1) * factor * 2

    def _max_chars(self, n):
        factor = self._decoder_factor()
        if self._kind == "sbcs":
            return n * factor
        if self._kind == "gb18030":
            return (n + 3) * factor
        return (n + 1) * factor

    def _default_decoding(self):
        return type(self._decoder_fallback) is BestFitDecoderFallback

    def _default_encoding(self):
        return type(self._encoder_fallback) is BestFitEncoderFallback

    def _decode_fast(self, data, start, end):
        if self._kind != "sbcs" or not self._default_decoding():
            return None
        if self._decode_map is None:
            kinds, values, _ = self._table.root
            self._decode_map = {b: values[b] for b in range(256)}
        return bytes(data[start:end]).decode("latin-1").translate(self._decode_map)

    def _encode_fast(self, text):
        if self._kind not in ("sbcs", "dbcs") or not self._default_encoding():
            return None
        if self._encode_map is None:
            self._encode_map = _EncodeMap(self)
        return text.translate(self._encode_map).encode("latin-1")

    def _decode(self, data, start, end, fallback, state=None):
        out = []
        resume = start
        if self._kind == "gb18030" and state is not None and state.leftover:
            resume = self._decode_carried(data, start, end, fallback, state, out)
            if state.leftover:
                return "".join(out)
        data, origin, i, end = begin(data, start, end, state)
        i = max(i, resume)
        kinds0, values0, _ = self._table.root
        nodes = self._table.nodes
        while i < end:
            b = data[i]
            k = kinds0[b]
            if k == "m":
                out.append(values0[b])
                i += 1
                continue
            if k != "p":
                n = int(k)
                out.append(fallback(data[i:i + n], i - origin, values0[b]))
                i += n
                continue
            prefix = data[i:i + 1]
            j = i + 1
            while True:
                node = nodes.get(prefix)
                if node is None:
                    i = self._decode_long(data, origin, end, i, out, fallback, state)
                    break
                kinds, values, tail = node
                if j >= end:
                    if hold(state, data, i, end):
                        i = end
                        break
                    n, fit = tail
                    out.append(fallback(data[i:i + n], i - origin, fit))
                    i += n
                    break
                c = data[j]
                k = kinds[c]
                if k == "m":
                    out.append(values[c])
                    i = j + 1
                    break
                if k == "p":
                    prefix = data[i:j + 1]
                    j += 1
                    continue
                n = int(k)
                out.append(fallback(data[i:i + n], i - origin, values[c]))
                i += n
                break
        return "".join(out)

    def _decode_long(self, data, start, end, i, out, fallback, state=None):
        if i + 3 >= end:
            if hold(state, data, i, end):
                return end
            out.append(fallback(data[i:i + 2], i - start))
            return i + 2
        if not 0x81 <= data[i + 2] <= 0xFE or not 0x30 <= data[i + 3] <= 0x39:
            out.append(fallback(data[i:i + 1], i - start))
            return i + 1
        char = self._four_char(linear_of(data[i:i + 4]))
        out.append(char if char is not None else fallback(data[i:i + 4], i - start))
        return i + 4

    def _decode_carried(self, data, start, end, fallback, state, out):
        kinds0, values0, _ = self._table.root
        work = list(state.leftover)
        state.leftover = b""
        p = start

        def need(k):
            nonlocal p
            while len(work) < k and p < end:
                work.append(data[p])
                p += 1
            return len(work) >= k

        while work:
            b = work[0]
            if not 0x81 <= b <= 0xFE:
                out.append(values0[b] if kinds0[b] == "m" else fallback(bytes((b,)), p - start - 1, values0[b]))
                del work[0]
                continue
            if not need(2):
                if not state.flush:
                    state.leftover = bytes(work)
                    return p
                out.append(fallback(bytes((b,)), p - start - 1, self._table.nodes[bytes((b,))][2][1]))
                del work[0]
                continue
            t = work[1]
            if 0x30 <= t <= 0x39:
                need(4)
                if len(work) < 4:
                    if not state.flush:
                        state.leftover = bytes(work)
                        return p
                    out.append(fallback(bytes((b,)), p - start - 1))
                    del work[0]
                    continue
                if not 0x81 <= work[2] <= 0xFE or not 0x30 <= work[3] <= 0x39:
                    out.append(fallback(bytes((b,)), p - start - 1))
                    del work[0]
                    continue
                char = self._four_char(linear_of(bytes(work[:4])))
                out.append(char if char is not None else fallback(bytes(work[:4]), p - start - 4))
                del work[:4]
                continue
            kinds, values, _ = self._table.nodes[bytes((b,))]
            k = kinds[t]
            if k == "m":
                out.append(values[t])
                del work[:2]
                continue
            n = int(k)
            out.append(fallback(bytes(work[:n]), p - start - len(work[:n]) if n == 2 else p - start - 1,
                                values[t]))
            del work[:n]
        return p

    def _four_char(self, linear):
        if SUPPLEMENTARY <= linear < SUPPLEMENTARY + 0x100000:
            return chr(0x10000 + linear - SUPPLEMENTARY)
        ranges = self._table.ranges
        low, high = 0, len(ranges)
        while low < high:
            middle = (low + high) // 2
            if ranges[middle][0] <= linear:
                low = middle + 1
            else:
                high = middle
        if low:
            first, char, count = ranges[low - 1]
            if linear < first + count:
                return chr(char + linear - first)
        return None

    def _encode(self, units, start, end, fallback, state=None):
        units, origin, i, end = begin_units(units, start, end, state)
        inverse = self._table.inverse
        fit = self._table.fit
        out = bytearray()
        while i < end:
            u = units[i]
            found = inverse.get(u)
            if found is not None:
                out += found
                i += 1
                continue
            if 0xD800 <= u <= 0xDBFF and i + 1 < end and 0xDC00 <= units[i + 1] <= 0xDFFF:
                pair = self._encode_pair(u, units[i + 1])
                if pair is not None:
                    out += pair
                    i += 2
                    continue
                replacement = fallback(units[i:i + 2], i - origin, self._table.fit_pair)
                i += 2
            elif 0xD800 <= u <= 0xDBFF and i + 1 == end and hold_units(state, units, i, end):
                break
            else:
                replacement = fallback([u], i - origin, fit.get(u, "?"))
                i += 1
            for r in replacement:
                found = inverse.get(r)
                if found is None:
                    raise recursive([r])
                out += found
        return out

    def _encode_pair(self, high, low):
        if self._kind != "gb18030":
            return None
        return four(SUPPLEMENTARY + ((high - 0xD800) << 10) + low - 0xDC00)


for _kind in ("sbcs", "dbcs", "eucjp", "gb18030"):
    register(_kind, CodePageEncoding._make)
