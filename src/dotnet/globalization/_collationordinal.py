from __future__ import annotations
import sys
from array import array

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _collationdata
else:
    _collationdata = _lazy_import(globals(), '_collationdata', 'dotnet.globalization', '_collationdata')


def units(s):
    result = array("H", s.encode("utf-16-le", "surrogatepass"))
    if sys.byteorder != "little":
        result.byteswap()
    return result.tolist()


def _points(values):
    data = array("H", values)
    if sys.byteorder != "little":
        data.byteswap()
    return len(data.tobytes().decode("utf-16-le", "surrogatepass"))


def _high(c):
    return 0xD800 <= c <= 0xDBFF


def _low(c):
    return 0xDC00 <= c <= 0xDFFF


def _upper(c):
    return _collationdata.ordinal_upper().get(c, c)


def _pair(high, low):
    return 0x10000 + ((high - 0xD800) << 10) + (low - 0xDC00)


def compare(a, b):
    a = units(a)
    b = units(b)
    for x, y in zip(a, b):
        if x != y:
            return x - y
    return len(a) - len(b)


def _compare_ignore_case(a, b):
    length = min(len(a), len(b))
    i = 0
    while i < length:
        x = a[i]
        y = b[i]
        if not (_high(x) and i < len(a) - 1 and _low(a[i + 1])):
            if not (_high(y) and i < len(b) - 1 and _low(b[i + 1])):
                if x == y:
                    i += 1
                    continue
                x = _upper(x)
                y = _upper(y)
                if x == y:
                    i += 1
                    continue
                return x - y
            return -1
        if not (_high(y) and i < len(b) - 1 and _low(b[i + 1])):
            return 1
        if x == y and a[i + 1] == b[i + 1]:
            i += 2
            continue
        x = _upper(_pair(x, a[i + 1]))
        y = _upper(_pair(y, b[i + 1]))
        if x == y:
            i += 2
            continue
        return x - y
    return len(a) - len(b)


def compare_ignore_case(a, b):
    return _compare_ignore_case(units(a), units(b))


def _matches(source, at, value):
    i = 0
    j = at
    last = len(value) - 1
    while i <= last:
        v = value[i]
        s = source[j]
        if not _high(v) or i == last:
            if v != s and _upper(v) != _upper(s):
                return False
            i += 1
            j += 1
            continue
        if _high(s) and j + 1 < len(source) and _low(source[j + 1]) and _low(value[i + 1]):
            if _upper(_pair(s, source[j + 1])) != _upper(_pair(v, value[i + 1])):
                return False
            i += 2
            j += 2
            continue
        if v != s:
            return False
        i += 1
        j += 1
    return True


def index_of_ignore_case(source, value, forward):
    s = units(source)
    v = units(value)
    if not v:
        return 0 if forward else len(source)
    if len(v) > len(s):
        return -1
    starts = range(len(s) - len(v) + 1) if forward else range(len(s) - len(v), -1, -1)
    for at in starts:
        if _matches(s, at, v):
            return _points(s[:at])
    return -1


def starts_with_ignore_case(source, prefix):
    s = units(source)
    p = units(prefix)
    return len(p) <= len(s) and _compare_ignore_case(s[:len(p)], p) == 0


def ends_with_ignore_case(source, suffix):
    s = units(source)
    p = units(suffix)
    return len(p) <= len(s) and _compare_ignore_case(s[len(s) - len(p):], p) == 0


def utf16_length(s):
    return len(s) + sum(1 for c in s if ord(c) > 0xFFFF)
