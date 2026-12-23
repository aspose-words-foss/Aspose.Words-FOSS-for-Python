from __future__ import annotations
import typing

from aspose.foundation.fonts.truetype.opentypereader import OpenTypeReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype import opentypetabletag
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
    from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
    from aspose.foundation.fonts.ttc.ttcphysicalfontdata import TtcPhysicalFontData
    from aspose.foundation.fonts.ttc.ttcreader import TtcReader
    from aspose.foundation.fonts.truetype.ttfontnames import TTFontNames
else:
    opentypetabletag = _lazy_import(globals(), 'opentypetabletag', 'aspose.foundation.fonts.truetype', 'opentypetabletag')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    SfntReader = _lazy_import(globals(), 'SfntReader', 'aspose.foundation.fonts.sfnt.sfntreader', 'SfntReader')
    TtcPhysicalFontData = _lazy_import(globals(), 'TtcPhysicalFontData', 'aspose.foundation.fonts.ttc.ttcphysicalfontdata', 'TtcPhysicalFontData')
    TtcReader = _lazy_import(globals(), 'TtcReader', 'aspose.foundation.fonts.ttc.ttcreader', 'TtcReader')
    TTFontNames = _lazy_import(globals(), 'TTFontNames', 'aspose.foundation.fonts.truetype.ttfontnames', 'TTFontNames')


class TtcOpenTypeReader(OpenTypeReader):
    def __init__(self, stream: typing.IO[bytes], data: TtcPhysicalFontData) -> None:
        super().__init__(stream)
        self.__data: TtcPhysicalFontData = data
        self.__face_index: int = 0

    def check_font_name(self, fontName: str) -> bool:
        reader = SfntReader(self.base_stream)
        if not reader.try_read_header():
            return False
        if not reader.table_record_entries.contains_key(opentypetabletag.Name):
            return False

        reader.seek_to_table(opentypetabletag.Name)
        names = TTFontNames.read(self.binary_reader)
        for name in names.full_font_names_all_languages:
            if stringutil.equals_ordinal_ignore_case(fontName, name):
                return True
        return False

    def find_ttc_font_index(self, reader: TtcReader, fullFontName: str) -> int:
        i = 0
        while i < reader.number_of_fonts:
            reader.seek_to_font(i)
            if self.check_font_name(fullFontName):
                return i
            i += 1
        return -1

    def get_updated_font_data(self) -> PhysicalFontData:
        return TtcPhysicalFontData(self.__data.file_data, self.__face_index, self.__data.full_font_name)

    @property
    def invalid_data_message(self) -> str:
        return "The TTC font is invalid."

    def try_read_header(self) -> bool:
        ttc_reader = TtcReader(self.binary_reader)
        if not ttc_reader.try_read_header():
            return False
        if self.__data.ttc_index_present:
            self.__face_index = self.__data.ttc_index
        else:
            self.__face_index = self.find_ttc_font_index(ttc_reader, self.__data.full_font_name)
        if self.__face_index < 0 or self.__face_index >= ttc_reader.number_of_fonts:
            return False
        ttc_reader.seek_to_font(self.__face_index)
        return super().try_read_header()