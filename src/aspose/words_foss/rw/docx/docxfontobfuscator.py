from __future__ import annotations
import typing
import uuid

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import FormatException
    from aspose.foundation.base import arrayutil
    from aspose.foundation.common import randomutil
    from aspose.words_foss.model.fonts.embeddedfont import EmbeddedFont
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')

__obfuscated_data_length: int = 32


def de_obfuscate(fontData: list[int], fontKey: str) -> None:
    if fontData is None:
        raise ArgumentNullException("fontData")
    if fontKey is None:
        raise ArgumentNullException("g")
    try:
        guid = str(uuid.UUID(fontKey))
    except ValueError:
        raise FormatException("Unrecognized Guid format.") from None

    obfuscate_or_deobfuscate_font_data(fontData, guid)


def obfuscate_or_deobfuscate_font_data(fontData: list[int], guid: str) -> None:
    data_pos = 0
    guid_bytes = arrayutil.guid_to_byte_array(guid)

    for pass_ in range(2):
        i = len(guid_bytes) - 1
        while i >= 0 and data_pos < len(fontData):
            fontData[data_pos] ^= guid_bytes[i]
            data_pos += 1
            i -= 1


def write_obfuscated_to_stream(embeddedFont: EmbeddedFont, outputStream: typing.IO[bytes]) -> str:
    font_data = embeddedFont.data

    if font_data is None:
        raise ArgumentNullException("fontData")

    head_length = min(len(font_data), __obfuscated_data_length)
    obfuscated_head = list(font_data[:head_length])

    guid = randomutil.new_guid(font_data)

    obfuscate_or_deobfuscate_font_data(obfuscated_head, guid)

    streams.write(outputStream, obfuscated_head, 0, len(obfuscated_head))
    streams.write(
        outputStream,
        font_data,
        len(obfuscated_head),
        len(embeddedFont.data) - len(obfuscated_head),
    )

    return "{" + str(uuid.UUID(guid)).upper() + "}"