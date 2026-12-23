from __future__ import annotations
from bisect import bisect_right
from functools import cache


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import _data
    from dotnet.globalization.unicodecategory import UnicodeCategory
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _data = _lazy_import(globals(), '_data', 'dotnet.globalization', '_data')
    UnicodeCategory = _lazy_import(globals(), 'UnicodeCategory', 'dotnet.globalization.unicodecategory', 'UnicodeCategory')

LAST = 0x10FFFF


@cache
def _categories():
    runs = _data.unicode()["categories"]
    return [r[0] for r in runs], [UnicodeCategory(r[1]) for r in runs]


@cache
def _values(kind):
    return {int(k): v for k, v in _data.unicode()[kind].items()}


def _point(ch, index, param="s"):
    if index is None:
        if isinstance(ch, int):
            if ch < 0 or ch > LAST:
                raise ArgumentOutOfRangeException("codePoint")
            return ch
        return ord(ch)
    if ch is None:
        raise ArgumentNullException(param)
    if index < 0 or index >= len(ch):
        raise ArgumentOutOfRangeException("index")
    first = ord(ch[index])
    if 0xD800 <= first <= 0xDBFF and index + 1 < len(ch):
        second = ord(ch[index + 1])
        if 0xDC00 <= second <= 0xDFFF:
            return 0x10000 + ((first - 0xD800) << 10) + (second - 0xDC00)
    return first


def category(point):
    starts, cats = _categories()
    return cats[bisect_right(starts, point) - 1]


class CharUnicodeInfo:

    @staticmethod
    def get_unicode_category(ch, index=None):
        return category(_point(ch, index))

    @staticmethod
    def get_decimal_digit_value(ch, index=None):
        return _values("decimals").get(_point(ch, index), -1)

    @staticmethod
    def get_digit_value(ch, index=None):
        return _values("digits").get(_point(ch, index), -1)

    @staticmethod
    def get_numeric_value(ch, index=None):
        return float(_values("numeric").get(_point(ch, index), -1))
