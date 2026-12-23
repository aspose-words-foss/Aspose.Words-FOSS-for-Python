from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docstringutil
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
else:
    docstringutil = _lazy_import(globals(), 'docstringutil', 'aspose.words_foss.model.nrx', 'docstringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


def _utf16_length(text: str) -> int:
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


def _utf16_substring(text: str, count: int) -> str:
    units = text.encode("utf-16-le", "surrogatepass")
    return units[:2 * count].decode("utf-16-le", "surrogatepass")


def _cs_div(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def write_ansi_string(writer: BinaryWriter, text: str, codePage: int, writeLength: bool) -> None:
    if writeLength:
        writer.write_int_16(((_utf16_length(text) + 1 + 0x8000) & 0xFFFF) - 0x8000)

    writer.write_bytes(Encoding.get_encoding(codePage).get_bytes(text))
    writer.write_byte(0x00)


def write_w_char(value: str, writer: BinaryWriter) -> int:
    data = [0] * docstringutil.get_w_char_length_bytes(value)
    unicode_encoding = docstringutil.get_encoding(True)
    unicode_encoding.get_bytes(value, 0, _utf16_length(value), data, 0)
    writer.write_bytes(data)
    return len(data)


def write_w_char_with_length_bytes(value: str, writer: BinaryWriter) -> None:
    writer.write_int_32(docstringutil.get_w_char_length_bytes(value))
    write_w_char(value, writer)


def write_w_char_with_length_chars(value: str, writer: BinaryWriter) -> None:
    writer.write_int_32(docstringutil.get_w_char_length_chars(value))
    write_w_char(value, writer)


def write_word_string(value: str, maxLengthChars: int, writer: BinaryWriter, isUnicode: bool, isTerminator: bool) -> int:
    start_pos = int(writer.base_stream.tell())

    value = "" if value is None else value

    if _utf16_length(value) > maxLengthChars:
        value = _utf16_substring(value, maxLengthChars)

    if isUnicode:
        writer.write_u_int_16(_utf16_length(value) & 0xFFFF)
        data = docstringutil.get_encoding(True).get_bytes(value)
        writer.write_bytes(data)
        if isTerminator:
            writer.write_u_int_16(0)
    else:
        # WORDSNET-4502 A string is longer than maximum that can be encoded by a byte. Let's truncate.
        max_1252_string_length = 0xFF
        length = min(_utf16_length(value), max_1252_string_length)
        writer.write_byte(length)
        data = docstringutil.get_encoding(False).get_bytes(value)
        writer.write_bytes(data, 0, length)
        if isTerminator:
            writer.write_byte(0)

    return int(writer.base_stream.tell()) - start_pos


def write_word_string_with_pad(value: str, writer: BinaryWriter, totalLength: int) -> None:
    # RESILIENCY Prevent writing more than specified by the caller.
    max_length_chars = _cs_div(totalLength, 2) - 1
    length_chars = min(_utf16_length(value), max_length_chars)

    writer.write_u_int_16(length_chars & 0xFFFF)

    unicode_encoding = docstringutil.get_encoding(True)
    data = unicode_encoding.get_bytes(value)
    length_bytes = length_chars * 2
    writer.write_bytes(data, 0, length_bytes)

    # Minus 2 because wrote two bytes already.
    pad_length = totalLength - length_bytes - 2
    writer.write_bytes([0] * pad_length)