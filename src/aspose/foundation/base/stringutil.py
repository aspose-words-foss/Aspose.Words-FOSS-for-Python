from __future__ import annotations
from aspose.foundation.base.stringutil_partial_part_1 import ascii_lower_case, compare_string_sort, contains, contains_any_whitespaces, contains_only_ascii, contains_only_spaces, contains_only_whitespaces, index_of_ignore_case, index_of_letter, index_of_non_whitespace, index_of_not_equal_to, index_of_whitespace, is_ascii_lower_case, is_ascii_upper_case, is_dash, is_decimal, is_digit, is_double_quote, is_ends_with, is_hexadecimal, is_letter, is_letter_or_digit, is_private_use_category, is_punctuation_mark, is_white_space, last_index_of_non_whitespace, null_to_empty_string, null_to_string, remove_all_whitespaces, truncate

import base64
import re
import typing
import unicodedata
from typing import overload

from aspose.foundation.base.charcase import CharCase
from aspose.foundation.base import platformutilpal
from aspose.foundation.base import stringutilpal
from dotnet.encoding import StringBuilder
from dotnet.exceptions import (
    ArgumentNullException,
    ArgumentOutOfRangeException,
    FormatException,
    IndexOutOfRangeException,
    InvalidOperationException,
)
from dotnet.globalization import CultureInfo
from aspose.foundation import _fast_paths


__hex_chars: list[str] = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']


def _units(s: str) -> list[int]:
    if _fast_paths.ENABLED and type(s) is str and s.isascii():
        return list(s.encode("ascii"))
    return _units_port(s)

def _units_port(s: str) -> list[int]:
    data = s.encode("utf-16-le", "surrogatepass")
    return [data[i] | (data[i + 1] << 8) for i in range(0, len(data), 2)]


def _from_units(units: list[int]) -> str:
    data = bytearray()
    for u in units:
        data.append(u & 0xFF)
        data.append((u >> 8) & 0xFF)
    return data.decode("utf-16-le", "surrogatepass")


def _sub16(s: str, start: int, length: int) -> str:
    return _from_units(_units(s)[start:start + length])


def _is_white_space(c: str) -> bool:
    return unicodedata.category(c) in ("Zs", "Zl", "Zp") or ord(c) in (0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x85)


def _is_letter_or_digit(c: str) -> bool:
    cat = unicodedata.category(c)
    return cat[0] == "L" or cat == "Nd"


def _char_upper(c: str) -> str:
    u = CultureInfo.current_culture.text_info.to_upper(c)
    return u if len(u) == 1 else c


def _char_lower(c: str) -> str:
    u = CultureInfo.current_culture.text_info.to_lower(c)
    return u if len(u) == 1 else c


def _invariant_upper(u: int) -> int:
    ch = CultureInfo.invariant_culture.text_info.to_upper(chr(u))
    return ord(ch) if len(ch) == 1 else u


def _invariant_lower(u: int) -> int:
    ch = CultureInfo.invariant_culture.text_info.to_lower(chr(u))
    return ord(ch) if len(ch) == 1 else u


@overload
def bytes_to_hex(bytes: list[int], startIndex: int, length: int, reversed: bool, /) -> str: ...
@overload
def bytes_to_hex(bytes: list[int], /) -> str: ...
def bytes_to_hex(bytes: list[int], startIndex: int = ..., length: int = ..., reversed: bool = ..., /) -> str:
    if startIndex is ...:
        startIndex = 0
        length = len(bytes)
        reversed = False

    sb = StringBuilder(length * 2)

    step = -1 if reversed else 1

    if reversed:
        startIndex += length - 1

    for _ in range(length):
        if not (0 <= startIndex < len(bytes)):
            raise IndexOutOfRangeException()
        sb.append(byte_to_hex(bytes[startIndex]))
        startIndex += step

    return sb.to_string()


def append_comma_separated(list: str, item: str) -> str:
    if not has_chars(list):
        return item

    if not has_chars(item):
        return list

    return f"{list},{item}"


def byte_to_hex(b: int) -> list[str]:
    return [__hex_chars[(b >> 4) & 0x0F], __hex_chars[b & 0x0F]]


def capitalize_string(s: str) -> str:
    if s is None:
        raise ArgumentNullException("s")

    builder = StringBuilder(s)
    for i in range(builder.length):
        c = builder[i]
        if not is_word_break_char(c):
            builder[i] = _char_upper(c)
            break

    return builder.to_string()


def capitalize_words(s: str) -> str:
    if s is None:
        raise ArgumentNullException("s")

    is_inside_word = False
    builder = StringBuilder(s)

    for i in range(builder.length):
        c = builder[i]
        if is_word_break_char(c):
            is_inside_word = False
        elif not is_inside_word:
            builder[i] = _char_upper(c)
            is_inside_word = True
        else:
            builder[i] = _char_lower(c)

    return builder.to_string()


def compare_ordinal_ignore_case(a: object, b: object) -> int:
    if a is b:
        return 0
    if a is None:
        return -1
    if b is None:
        return 1

    s1 = a
    s2 = b
    n1 = len(_units(s1))
    n2 = len(_units(s2))

    result = compare_ordinal_ignore_case_core(s1, s2, min(n1, n2))

    return result if result != 0 else (n1 - n2)


def compare_ordinal_ignore_case_core(s1: str, s2: str, n: int) -> int:
    u1 = _units(s1)
    u2 = _units(s2)

    for i in range(n):
        c1 = u1[i]
        c2 = u2[i]

        if c1 == c2:
            continue

        if (c1 | c2) <= 0x7F:
            if 0x61 <= c1 <= 0x7A:
                c1 ^= 0x20
            if 0x61 <= c2 <= 0x7A:
                c2 ^= 0x20
            if c1 != c2:
                return c1 - c2
        else:
            c1 = _invariant_upper(c1)
            c2 = _invariant_upper(c2)
            if c1 != c2:
                c1 = _invariant_lower(c1)
                c2 = _invariant_lower(c2)
                if c1 != c2:
                    return c1 - c2

    return 0


def convert_from_base_64_safe(base64String: str) -> list[int]:
    return try_convert_from_base_64_string(base64String, True)


def ellipsisize(s: str, length: int) -> str:
    if length <= 0 or not has_chars(s):
        return ""
    n = len(_units(s))
    if length >= n:
        return s
    if length <= 3:
        return _sub16(s, 0, length)
    return _sub16(s, 0, length - 3) + "..."


def equals_ignore_case(a: str, b: str) -> bool:
    return equals_ordinal_ignore_case(a, b)


@overload
def equals_ordinal_ignore_case(s1: str, s2: str, /) -> bool: ...
@overload
def equals_ordinal_ignore_case(s1: str, s2: str, isStartsWith: bool, /) -> bool: ...
@overload
def equals_ordinal_ignore_case(s1: str, s2: str, /) -> bool: ...
@overload
def equals_ordinal_ignore_case(s1: str, s2: str, isStartsWith: bool, /) -> bool: ...
def equals_ordinal_ignore_case(s1: str, s2: str, isStartsWith: bool = ..., /) -> bool:
    if (_fast_paths.ENABLED and s1 is not s2 and type(s1) is str and type(s2) is str
            and s1.isascii() and s2.isascii()):
        starts_with = False if isStartsWith is ... else isStartsWith
        n1 = len(s1)
        n2 = len(s2)
        if (starts_with and n1 < n2) or ((not starts_with) and n1 != n2):
            return False
        return s1[:n2].upper() == s2.upper()
    return _equals_ordinal_ignore_case_port(s1, s2, isStartsWith)

def _equals_ordinal_ignore_case_port(s1: str, s2: str, isStartsWith: bool = ..., /) -> bool:
    if isStartsWith is ...:
        isStartsWith = False

    if s1 is s2:
        return True

    if s1 is None or s2 is None:
        return False

    n1 = len(_units(s1))
    n2 = len(_units(s2))
    if (isStartsWith and n1 < n2) or ((not isStartsWith) and n1 != n2):
        return False

    return compare_ordinal_ignore_case_core(s1, s2, n2) == 0


def format_char_case(s: str, charCase: CharCase) -> str:
    if charCase == CharCase.Upper:
        return CultureInfo.current_culture.text_info.to_upper(s)
    if charCase == CharCase.Lower:
        return CultureInfo.current_culture.text_info.to_lower(s)
    if charCase == CharCase.Caps:
        return capitalize_words(s)
    if charCase == CharCase.FirstCap:
        return capitalize_string(s)
    if charCase == CharCase.DbChar:
        return to_full_width(s)
    if charCase == CharCase.Default:
        return s
    raise InvalidOperationException("Unknown char case specified.")


def has_chars(value: str) -> bool:
    return value is not None and len(value) > 0


def hex_char_to_digit(digit: str) -> int:
    result = (letter_to_int(digit) + 10) if digit > '9' else (ord(digit) - ord('0'))

    if result < 0 or result > 15:
        raise ArgumentOutOfRangeException("digit")

    return result


def hex_to_bytes(hexString: str) -> list[int]:
    result: list[int] = []

    high = "\0"
    for ch in hexString:
        if not is_hex_digit(ch):
            continue

        if high == "\0":
            high = ch
        else:
            v1 = hex_char_to_digit(high)
            v2 = hex_char_to_digit(ch)
            result.append(((v1 << 4) | v2) & 0xFF)
            high = "\0"

    return result


def index_of_word_break(text: str) -> int:
    if text is not None:
        pos = 0
        for ch in text:
            if ord(ch) > 0xFFFF:
                # A character outside the BMP starts with a surrogate unit, which is a word break.
                return pos
            if is_word_break_char(ch):
                return pos
            pos += 1

    return -1


def is_hex_digit(ch: str) -> bool:
    return ("0" <= ch <= "9") or ("A" <= ch <= "F") or ("a" <= ch <= "f")


def is_null_or_empty(str: str) -> bool:
    return str is None or len(str) == 0


def is_word_break_char(c: str) -> bool:
    return not _is_letter_or_digit(c)


def letter_to_int(letter: str) -> int:
    base = ord("A") if ord(letter) <= ord("Z") else ord("a")
    result = ord(letter) - base

    if result < 0 or result > 25:
        raise ArgumentOutOfRangeException("letter")

    return result


def new_line() -> str:
    if platformutilpal.is_unix_like():
        return "\n"
    else:
        return "\r\n"


def object_to_log_string(obj: object, name: str) -> str:
    builder = StringBuilder()
    builder.append_format("{0} Start\n", name)

    for field_name, value in vars(obj).items():
        builder.append_format("{0}:{1}, 0x{1:X}\n", field_name, value)

    builder.append_format("{0} End", name)
    return builder.to_string()


def remove_substring(str: str, substr: str) -> str:
    if not has_chars(str) or not has_chars(substr):
        return str
    return str.replace(substr, "")


def restore_base_64_string(base64String: str) -> str:
    # The Base64 string must contain only the following characters: A-Z a-z 0-9 + / =
    restoredString = re.sub(r"[^A-Za-z0-9+/=]", "", base64String)
    restoredString = restoredString.rstrip("=")

    paddings = (4 - len(restoredString) % 4) % 4
    restoredString = stringutilpal.pad_right(restoredString, len(restoredString) + paddings, "=")

    return restoredString


def reverse_string(str: str) -> str:
    return _from_units(_units(str)[::-1])


def starts_with_ordinal_ignore_case(source: str, prefix: str) -> bool:
    return equals_ordinal_ignore_case(source, prefix, True)


def to_full_width(value: str) -> str:
    if not has_chars(value):
        return ""

    converted = StringBuilder()
    for c in _units(value):
        if 0x20 < c < 0x7F:
            converted.append(chr(0xFF00 | (c - 0x20)))
        elif c == 0x20:
            converted.append(chr(0x3000))
        else:
            converted.append(chr(c))

    return converted.to_string()


def trim_end(sb: StringBuilder) -> None:
    index = sb.length - 1
    while index >= 0 and _is_white_space(sb[index]):
        index -= 1

    sb.remove(index + 1, sb.length - (index + 1))


def trim_end_non_digits(input: str) -> str:
    units = _units(input)
    for i in range(len(units) - 1, -1, -1):
        if unicodedata.category(chr(units[i])) == "Nd":
            return _from_units(units[:i + 1])
    return input


def trim_right_cr_lf_stream(stream: typing.IO[bytes]) -> typing.IO[bytes]:
    return stream


@overload
def trim_start(value: str, length: int, /) -> str: ...
@overload
def trim_start(sb: StringBuilder, /) -> None: ...
def trim_start(value: str | StringBuilder, length: int = ..., /) -> str | None:
    if length is ...:
        sb = value
        index = 0
        while index < sb.length and _is_white_space(sb[index]):
            index += 1

        sb.remove(0, index)
        return None

    units = _units(value)
    index = 0
    while index < length and index < len(units) and _is_white_space(chr(units[index])):
        index += 1

    return _from_units(units[index:])


def try_convert_from_base_64(base64String: str) -> list[int]:
    return try_convert_from_base_64_string(base64String, False)


def try_convert_from_base_64_string(base64String: str, restoreBase64String: bool) -> list[int]:
    if not has_chars(base64String):
        return []

    valueToConvert = restore_base_64_string(base64String) if restoreBase64String else base64String
    try:
        # Convert.FromBase64String ignores white space.
        cleaned = "".join(ch for ch in valueToConvert if ch not in " \t\n\r\f\v")
        return list(base64.b64decode(cleaned, validate=True))
    except ValueError:
        return []