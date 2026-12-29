from __future__ import annotations

import unicodedata
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutilpal
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    stringutilpal = _lazy_import(globals(), 'stringutilpal', 'aspose.foundation.base', 'stringutilpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _units(text: str) -> list[str]:
    data = text.encode('utf-16-le', 'surrogatepass')
    return [data[i:i + 2].decode('utf-16-le', 'surrogatepass') for i in range(0, len(data), 2)]


def _from_units(units: list[str]) -> str:
    data = b''.join(u.encode('utf-16-le', 'surrogatepass') for u in units)
    return data.decode('utf-16-le', 'surrogatepass')


def _simple_upper(u: str) -> str:
    up = u.upper()
    return up if len(up) == 1 else u


def _fold(units: list[str]) -> list[str]:
    return [_simple_upper(u) for u in units]


def _find(hay: list[str], needle: list[str]) -> int:
    n = len(needle)
    for i in range(len(hay) - n + 1):
        if hay[i:i + n] == needle:
            return i
    return -1


def _is_white_space_char(c: str) -> bool:
    if c in ('\t', '\n', '\v', '\f', '\r', '\x85'):
        return True
    return unicodedata.category(c) in ('Zs', 'Zl', 'Zp')


def _is_letter_unit(c: str) -> bool:
    return unicodedata.category(c).startswith('L')


def ascii_lower_case(c: str) -> str:
    if c.isascii():
        return c.lower()
    return "".join(ch.lower() if is_ascii_upper_case(ch) else ch for ch in c)


def compare_string_sort(a: str, b: str) -> int:
    return stringutilpal.compare_string_sort(a, b)


def contains(text: str, searchStr: str, ignoreCase: bool) -> bool:
    hay = _units(text)
    needle = _units(searchStr)
    if ignoreCase:
        hay = _fold(hay)
        needle = _fold(needle)
    return _find(hay, needle) >= 0


def contains_any_whitespaces(text: str) -> bool:
    for c in text:
        if _is_white_space_char(c):
            return True
    return False


def contains_only_ascii(value: str) -> bool:
    for c in value:
        if ord(c) > 127:
            return False
    return True


def contains_only_spaces(text: str) -> bool:
    for c in text:
        if c != ' ':
            return False
    return True


@overload
def contains_only_whitespaces(text: str, /) -> bool: ...
@overload
def contains_only_whitespaces(text: StringBuilder, /) -> bool: ...
def contains_only_whitespaces(text: str | StringBuilder, /) -> bool:
    return index_of_non_whitespace(text) == -1


def index_of_ignore_case(source: str, value: str) -> int:
    return _find(_fold(_units(source)), _fold(_units(value)))


def index_of_letter(text: str) -> int:
    if text is not None:
        for i, c in enumerate(_units(text)):
            if _is_letter_unit(c):
                return i
    return -1


@overload
def index_of_non_whitespace(text: str, /) -> int: ...
@overload
def index_of_non_whitespace(text: str, start: int, /) -> int: ...
@overload
def index_of_non_whitespace(text: StringBuilder, /) -> int: ...
def index_of_non_whitespace(text: str | StringBuilder, start: int = ..., /) -> int:
    if text is None:
        return -1
    if isinstance(text, StringBuilder):
        units = [text[i] for i in range(text.length)]
        start = 0
    else:
        if start is ...:
            start = 0
        if start < 0:
            return -1
        units = _units(text)
    for i in range(start, len(units)):
        if not _is_white_space_char(units[i]):
            return i
    return -1


def index_of_not_equal_to(text: str, value: str, start: int) -> int:
    if text is None:
        return -1
    if start < 0:
        raise ArgumentOutOfRangeException("start")
    units = _units(text)
    for i in range(start, len(units)):
        if units[i] != value:
            return i
    return -1


def index_of_whitespace(text: str) -> int:
    if text is not None:
        for i, c in enumerate(_units(text)):
            if _is_white_space_char(c):
                return i
    return -1


def is_ascii_lower_case(text: str) -> bool:
    if text is None:
        return True
    for c in text:
        if is_ascii_upper_case(c):
            return False
    return True


def is_ascii_upper_case(c: str) -> bool:
    return 'A' <= c <= 'Z'


def is_dash(ch: str) -> bool:
    return ch in ("\u2012", "\u2013", "\u2014", "\u2015")


def is_decimal(value: str) -> bool:
    for ch in _units(value):
        if not is_digit(ord(ch)):
            return False
    return True


def is_digit(ch: int) -> bool:
    return ord('0') <= ch <= ord('9')


def is_double_quote(ch: str) -> bool:
    return ch in (
        '"',
        "\u00ab",
        "\u201c",
        "\u201e",
        "\u00bb",
        "\u201d",
        "\u201f",
    )


def is_ends_with(text: StringBuilder, endSubstr: str) -> bool:
    if text is None or endSubstr is None:
        return False
    end_units = _units(endSubstr)
    i = text.length - 1
    j = len(end_units) - 1
    while i >= 0 and j >= 0:
        if text[i] != end_units[j]:
            return False
        i -= 1
        j -= 1
    return j == -1


def is_hexadecimal(value: str) -> bool:
    from aspose.foundation.base import stringutil
    for ch in _units(value):
        if not stringutil.is_hex_digit(ch):
            return False
    return True


def is_letter(ch: int) -> bool:
    return (ord('a') <= ch <= ord('z')) or (ord('A') <= ch <= ord('Z'))


def is_letter_or_digit(ch: int) -> bool:
    return is_letter(ch) or is_digit(ch)


def is_private_use_category(c: str) -> bool:
    return stringutilpal.is_private_use_category(c)


def is_punctuation_mark(c: str) -> bool:
    return c in ('!', '?', '.', ',', ':', ';', "\u00a1", "\u00bf")


def is_white_space(ch: int) -> bool:
    return ch in (32, 9, 13, 10)


def last_index_of_non_whitespace(text: StringBuilder) -> int:
    if text is not None:
        for i in range(text.length - 1, -1, -1):
            if not _is_white_space_char(text[i]):
                return i
    return -1


def null_to_empty_string(value: str) -> str:
    return '' if value is None else value


def null_to_string(value: object) -> str:
    return "null" if value is None else str(value)


def remove_all_whitespaces(text: str) -> StringBuilder:
    if text is None:
        return None
    sb = StringBuilder()
    for c in _units(text):
        if not _is_white_space_char(c):
            sb.append(c)
    return sb


def truncate(value: str, length: int) -> str:
    if value is None:
        return None
    units = _units(value)
    if len(units) <= length:
        return value
    if length < 0:
        raise ArgumentOutOfRangeException("length")
    return _from_units(units[:length])