from __future__ import annotations

from dotnet.collections import IComparer
from aspose.foundation import _fast_paths


class StringOrdinalComparer(IComparer):
    Default: StringOrdinalComparer

    def __init__(self) -> None:
        pass

    def compare(self, x: str, y: str) -> int:
        if (_fast_paths.ENABLED and x is not y and x and y and type(x) is str and type(y) is str
                and x.isascii() and y.isascii()):
            if x == y:
                return 0
            for a, b in zip(x, y):
                if a != b:
                    return ord(a) - ord(b)
            return len(x) - len(y)
        return self._compare_port(x, y)

    def _compare_port(self, x: str, y: str) -> int:
        # string.CompareOrdinal: null sorts first; otherwise the first UTF-16
        # units that differ give their difference, and when one is a prefix of
        # the other, the difference of the lengths. An empty string's first
        # unit is its terminator, 0, as in .NET.
        if x is y:
            return 0
        if x is None:
            return -1
        if y is None:
            return 1

        def units(s: str) -> list[int]:
            out: list[int] = []
            for ch in s:
                code = ord(ch)
                if code > 0xFFFF:
                    code -= 0x10000
                    out.append(0xD800 + (code >> 10))
                    out.append(0xDC00 + (code & 0x3FF))
                else:
                    out.append(code)
            return out

        ux = units(x)
        uy = units(y)
        first_x = ux[0] if ux else 0
        first_y = uy[0] if uy else 0
        if first_x != first_y:
            return first_x - first_y
        for a, b in zip(ux, uy):
            if a != b:
                return a - b
        return len(ux) - len(uy)


StringOrdinalComparer.Default = StringOrdinalComparer()