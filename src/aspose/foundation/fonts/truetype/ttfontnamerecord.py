from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.fonts.truetype.namestring import NameString
    from aspose.foundation.fonts.truetype.ttencoding import TTEncoding
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NameString = _lazy_import(globals(), 'NameString', 'aspose.foundation.fonts.truetype.namestring', 'NameString')
    TTEncoding = _lazy_import(globals(), 'TTEncoding', 'aspose.foundation.fonts.truetype.ttencoding', 'TTEncoding')


class TTFontNameRecord:
    def __init__(self) -> None:
        self.__platform_id: int = 0
        self.__encoding_id: int = 0
        self.__language_id: int = 0
        self.__name_id: NameString = NameString(0)
        self.__name: str = None

    @property
    def encoding_id(self) -> int:
        return self.__encoding_id

    @property
    def is_font_specific_name(self) -> bool:
        return TTFontNameRecord.is_font_specific_name_id(int(self.name_id))

    @staticmethod
    def is_font_specific_name_id(nameId: int) -> bool:
        return nameId >= 256 and nameId <= 32767

    @property
    def language_id(self) -> int:
        return self.__language_id

    @property
    def name(self) -> str:
        return self.__name

    @property
    def name_id(self) -> NameString:
        return self.__name_id

    @property
    def platform_id(self) -> int:
        return self.__platform_id

    @staticmethod
    def read(reader: BigEndianBinaryReader, tableStart: int, stringStorageOffset: int) -> TTFontNameRecord:
        platformId = reader.read_u_int_16()
        encodingId = reader.read_u_int_16()
        languageId = reader.read_u_int_16()
        nameId = NameString(reader.read_u_int_16())
        # String length (in bytes).
        length = reader.read_u_int_16()
        # String offset from start of storage area (in bytes).
        stringOffset = reader.read_u_int_16()

        encoding = TTEncoding.get_encoding(platformId, encodingId)
        name = None
        if encoding is not None:
            savePos = ((reader.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31
            reader.base_stream.seek(tableStart + stringStorageOffset + stringOffset)
            bytes = reader.read_bytes(length)
            name = encoding.get_string(bytes)
            reader.base_stream.seek(savePos)

        if name is None or not stringutil.has_chars(name):
            return None

        result = TTFontNameRecord()
        result.__platform_id = platformId
        result.__encoding_id = encodingId
        result.__language_id = languageId
        result.__name_id = nameId
        result.__name = name
        return result