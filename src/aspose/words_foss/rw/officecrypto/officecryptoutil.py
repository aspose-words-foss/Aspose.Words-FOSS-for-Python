from __future__ import annotations
from dotnet.encoding import Encoding
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter

__unicode_encoding: Encoding = Encoding.unicode


def get_w_char_length_bytes(value: str) -> int:
    return get_w_char_length_chars(value) * 2


def get_w_char_length_chars(value: str) -> int:
    # C# value.Length counts UTF-16 code units; a character outside the BMP is two.
    return sum(2 if ord(c) > 0xFFFF else 1 for c in value) + 1


def read_w_char(reader: BinaryReader, lengthBytes: int) -> str:
    if lengthBytes == 0:
        return ""
    data = reader.read_bytes(lengthBytes)
    return __unicode_encoding.get_string(data, 0, lengthBytes - 2)


def write_w_char(value: str, writer: BinaryWriter) -> int:
    data = [0] * get_w_char_length_bytes(value)
    # C# value.Length: UTF-16 code units of the string
    char_count = get_w_char_length_chars(value) - 1
    __unicode_encoding.get_bytes(value, 0, char_count, data, 0)
    writer.write_bytes(data)
    return len(data)