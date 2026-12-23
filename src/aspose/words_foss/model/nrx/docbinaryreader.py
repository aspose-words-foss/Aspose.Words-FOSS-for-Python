from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from aspose.foundation.io import streamutil
    from aspose.words_foss.model.nrx import docstringutil
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    docstringutil = _lazy_import(globals(), 'docstringutil', 'aspose.words_foss.model.nrx', 'docstringutil')


@overload
def read_a_char(reader: BinaryReader, lengthBytes: int, /) -> str: ...
@overload
def read_a_char(reader: BinaryReader, lengthBytes: int, codepage: int, /) -> str: ...
def read_a_char(reader: BinaryReader, lengthBytes: int, codepage: int = ..., /) -> str:
    if lengthBytes == 0:
        return ""
    data = reader.read_bytes(lengthBytes)
    if codepage is ...:
        win1252_encoding = docstringutil.get_encoding(False)
        return win1252_encoding.get_string(data, 0, lengthBytes - 1)
    encoding = Encoding.get_encoding(codepage)
    return encoding.get_string(data, 0, lengthBytes - 1)


def read_a_char_length_bytes(reader: BinaryReader) -> str:
    length_bytes = reader.read_int_32()
    return read_a_char(reader, length_bytes)


@overload
def read_ansi_string(reader: BinaryReader, length: int, codePage: int, /) -> str: ...
@overload
def read_ansi_string(reader: BinaryReader, codePage: int, /) -> str: ...
def read_ansi_string(reader: BinaryReader, length: int, codePage: int = ..., /) -> str:
    if codePage is ...:
        # Two-argument overload: the given value is the code page and the length is read here.
        codePage = length
        length = reader.read_int_16()
    data = reader.read_bytes(length - 1)
    reader.read_byte()
    return Encoding.get_encoding(codePage).get_string(data)


def read_chars(reader: BinaryReader, isUnicode: bool, count: int) -> list[str]:
    byte_count = count * 2 if isUnicode else count
    data = reader.read_bytes(byte_count)
    return docstringutil.get_encoding(isUnicode).get_chars(data)


def read_w_char(reader: BinaryReader, lengthBytes: int) -> str:
    if lengthBytes == 0:
        return ""
    data = reader.read_bytes(lengthBytes)
    unicode_encoding = docstringutil.get_encoding(True)
    return unicode_encoding.get_string(data, 0, lengthBytes - 2)


def read_w_char_with_length_bytes(reader: BinaryReader) -> str:
    length_bytes = reader.read_int_32()
    return read_w_char(reader, length_bytes)


def read_w_char_with_length_chars(reader: BinaryReader) -> str:
    length_bytes = reader.read_int_32() * 2
    return read_w_char(reader, length_bytes)


def read_word_string(reader: BinaryReader, isUnicode: bool, isTerminator: bool) -> str:
    if isUnicode:
        length = reader.read_u_int_16() * 2

        # WORDSNET-5512 Resilience from reading invalid strings.
        if not streamutil.has_enough_bytes_to_read(reader, length):
            length = 0

        data = reader.read_bytes(length)
        s = docstringutil.get_encoding(isUnicode).get_string(data)
        if isTerminator:
            reader.read_u_int_16()
        return s
    else:
        length = reader.read_byte()
        data = reader.read_bytes(length)
        s = docstringutil.get_encoding(isUnicode).get_string(data)
        if isTerminator:
            reader.read_byte()
        return s


def read_word_string_with_pad(reader: BinaryReader, totalLength: int) -> str:
    # (int) cast of a long: keeps the low 32 bits.
    start_pos = ((reader.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

    length_bytes = reader.read_u_int_16() * 2

    # RESILIENCY Prevent reading more than specified by the caller.
    # Minus 2 because read two bytes already.
    length_bytes = min(length_bytes, totalLength - 2)

    data = reader.read_bytes(length_bytes)
    unicode_encoding = docstringutil.get_encoding(True)
    result = unicode_encoding.get_string(data)

    # We must set the position to the end of the padding.
    reader.base_stream.seek(start_pos + totalLength)

    return result