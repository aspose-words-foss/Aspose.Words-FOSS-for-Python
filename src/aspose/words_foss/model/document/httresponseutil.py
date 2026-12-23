from __future__ import annotations
from collections.abc import Sequence

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')

_HEX_UPPER_CHARS = "0123456789ABCDEF"


def _utf16_units(s: str) -> list[str]:
    # C# strings are UTF-16: a character outside the BMP is two code units.
    units: list[str] = []
    for ch in s:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return units


def _is_hex_digit(c: str) -> bool:
    return ("0" <= c <= "9") or ("a" <= c <= "f") or ("A" <= c <= "F")


def _uri_hex_escape(character: str) -> str:
    # System.Uri.HexEscape(char): "%XX" with upper-case hex digits.
    code = ord(character)
    return "%" + _HEX_UPPER_CHARS[(code & 0xF0) >> 4] + _HEX_UPPER_CHARS[code & 0xF]


def _uri_is_hex_encoding(pattern: Sequence[str], index: int) -> bool:
    # System.Uri.IsHexEncoding(string, int)
    if len(pattern) - index < 3:
        return False
    return (pattern[index] == "%"
            and _is_hex_digit(pattern[index + 1])
            and _is_hex_digit(pattern[index + 2]))


def _uri_hex_unescape(pattern: Sequence[str], index: int) -> tuple[str, int]:
    # System.Uri.HexUnescape(string, ref int): returns the char and the new index.
    if (len(pattern) - index >= 3
            and pattern[index] == "%"
            and _is_hex_digit(pattern[index + 1])
            and _is_hex_digit(pattern[index + 2])):
        value = (int(pattern[index + 1], 16) << 4) | int(pattern[index + 2], 16)
        return chr(value), index + 3
    return pattern[index], index + 1


def append_name_part(builder: StringBuilder, c: str, needEncode: bool) -> None:
    if needEncode:
        for b in Encoding.UTF8.get_bytes(c):
            builder.append(_uri_hex_escape(chr(b)))
    else:
        builder.append(c)


def escape_mime_parameter_value(s: str, extFormat: bool) -> str:
    hex_body_len = 2  # Count of hex digits in hex-encoded character.

    is_by_pass = False  # True when process old format hex-encoded character.
    esc_hex_cnt = 0
    units = _utf16_units(s)
    hex_border = len(units) - hex_body_len  # Maximum position of first symbol with hex-encoded characters.
    builder = StringBuilder()

    for i in range(len(units)):
        c = units[i]
        # Check that current character is a part of hex-encoded characters.
        is_hex = (esc_hex_cnt > 0) or ((i < hex_border) and _uri_is_hex_encoding(units, i))

        if extFormat:
            # Process extended format character (filename*=).
            append_name_part(builder, c, not is_hex)
        else:
            # Process old format character (filename=).
            hex_encoded_str = ""

            if is_hex and esc_hex_cnt == 0:
                hex_encoded_str = "".join(units[i:i + hex_body_len + 1])

            is_by_pass = escape_old_format(builder, c, hex_encoded_str, esc_hex_cnt, is_hex, is_by_pass)

        # Set value for hex encoding counter.
        if is_hex:
            esc_hex_cnt = esc_hex_cnt + 1 if esc_hex_cnt < hex_body_len else 0

        # Reset flag when hex encoded character process complete.
        is_by_pass = is_by_pass and esc_hex_cnt > 0

    return builder.to_string()


def escape_old_format(builder: StringBuilder, c: str, hexEncodedStr: str, escHexCnt: int, isHex: bool, isByPass: bool) -> bool:
    # Encode and decode characters if it is needed for properly download file by browser.
    # Safari works properly when ASCII characters is not hex-encoded.
    if not isHex or isByPass:
        need_encode = is_need_encode(c)
        append_name_part(builder, c, need_encode)
    elif escHexCnt == 0:
        cur_val, _ = _uri_hex_unescape(hexEncodedStr, 0)
        isByPass = is_need_encode(cur_val)
        cur_val = c if isByPass else cur_val
        append_name_part(builder, cur_val, False)

    return isByPass


def is_need_encode(c: str) -> bool:
    # "," - 44. If character is not hex-encoded Safari and Chrome do not work properly.
    # ";" - 59. If character is not hex-encoded Safari does not work properly.
    return (ord(c) > 127) or (c == ",") or (c == ";")