from __future__ import annotations

import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype import opentypetabletag
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.fonts.truetype.cmap import Cmap
    from aspose.foundation.fonts.truetype.colrtable import ColrTable
    from aspose.foundation.fonts.truetype.cpaltable import CpalTable
    from aspose.foundation.fonts.truetype.cvttable import CvtTable
    from dotnet.collections import SortedList
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.truetype.fontheader import FontHeader
    from aspose.foundation.fonts.truetype.fontmetrics import FontMetrics
    from aspose.foundation.fonts.truetype.horizontalheader import HorizontalHeader
    from aspose.foundation.fonts.truetype.horizontalmetrics import HorizontalMetrics
    from aspose.foundation.fonts.ifontdata import IFontData
    from aspose.foundation.fonts.truetype.maximumprofile import MaximumProfile
    from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
    from aspose.foundation.fonts.truetype.postscript import PostScript
    from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
    from aspose.foundation.fonts.ttc.ttcphysicalfontdata import TtcPhysicalFontData
    from aspose.foundation.fonts.truetype.ttfontnames import TTFontNames
    from aspose.foundation.fonts.truetype.verticalheader import VerticalHeader
    from aspose.foundation.fonts.truetype.verticalmetrics import VerticalMetrics
else:
    opentypetabletag = _lazy_import(globals(), 'opentypetabletag', 'aspose.foundation.fonts.truetype', 'opentypetabletag')
    Cmap = _lazy_import(globals(), 'Cmap', 'aspose.foundation.fonts.truetype.cmap', 'Cmap')
    ColrTable = _lazy_import(globals(), 'ColrTable', 'aspose.foundation.fonts.truetype.colrtable', 'ColrTable')
    CpalTable = _lazy_import(globals(), 'CpalTable', 'aspose.foundation.fonts.truetype.cpaltable', 'CpalTable')
    CvtTable = _lazy_import(globals(), 'CvtTable', 'aspose.foundation.fonts.truetype.cvttable', 'CvtTable')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FontHeader = _lazy_import(globals(), 'FontHeader', 'aspose.foundation.fonts.truetype.fontheader', 'FontHeader')
    FontMetrics = _lazy_import(globals(), 'FontMetrics', 'aspose.foundation.fonts.truetype.fontmetrics', 'FontMetrics')
    HorizontalHeader = _lazy_import(globals(), 'HorizontalHeader', 'aspose.foundation.fonts.truetype.horizontalheader', 'HorizontalHeader')
    HorizontalMetrics = _lazy_import(globals(), 'HorizontalMetrics', 'aspose.foundation.fonts.truetype.horizontalmetrics', 'HorizontalMetrics')
    MaximumProfile = _lazy_import(globals(), 'MaximumProfile', 'aspose.foundation.fonts.truetype.maximumprofile', 'MaximumProfile')
    PostScript = _lazy_import(globals(), 'PostScript', 'aspose.foundation.fonts.truetype.postscript', 'PostScript')
    SfntReader = _lazy_import(globals(), 'SfntReader', 'aspose.foundation.fonts.sfnt.sfntreader', 'SfntReader')
    TtcPhysicalFontData = _lazy_import(globals(), 'TtcPhysicalFontData', 'aspose.foundation.fonts.ttc.ttcphysicalfontdata', 'TtcPhysicalFontData')
    TTFontNames = _lazy_import(globals(), 'TTFontNames', 'aspose.foundation.fonts.truetype.ttfontnames', 'TTFontNames')
    VerticalHeader = _lazy_import(globals(), 'VerticalHeader', 'aspose.foundation.fonts.truetype.verticalheader', 'VerticalHeader')
    VerticalMetrics = _lazy_import(globals(), 'VerticalMetrics', 'aspose.foundation.fonts.truetype.verticalmetrics', 'VerticalMetrics')


class OpenTypeReader:
    def __init__(self, stream: typing.IO[bytes]) -> None:
        self.__is_initialized = False
        self.__head = None
        self.__hhea = None
        self.__vhea = None
        self.__maxp = None
        self.__name = None
        self.__os_2 = None
        self.__hmtx = None
        self.__vmtx = None
        self.__cmap = None
        self.__post = None
        self.__cvt = None
        self.__colr = None
        self.__cpal = None
        self.__sfnt_reader = SfntReader(stream)

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self.sfnt_reader.base_stream

    @property
    def binary_reader(self) -> BigEndianBinaryReader:
        return self.sfnt_reader.binary_reader

    @property
    def cmap(self) -> Cmap:
        if self.__cmap is None:
            self.sfnt_reader.seek_to_table(opentypetabletag.Cmap)
            self.__cmap = Cmap.read(self.binary_reader)
        return self.__cmap

    @property
    def colr(self) -> ColrTable:
        if self.__colr is None and self.contains_table(opentypetabletag.Colr):
            self.sfnt_reader.seek_to_table(opentypetabletag.Colr)
            self.__colr = ColrTable(self.binary_reader)
        return self.__colr

    def contains_table(self, tag: str) -> bool:
        return self.sfnt_reader.table_record_entries.contains_key(tag)

    @property
    def cpal(self) -> CpalTable:
        if self.__cpal is None and self.contains_table(opentypetabletag.Cpal):
            self.sfnt_reader.seek_to_table(opentypetabletag.Cpal)
            self.__cpal = CpalTable(self.binary_reader)
        return self.__cpal

    @overload
    @staticmethod
    def create(stream: typing.IO[bytes], data: PhysicalFontData, /) -> OpenTypeReader: ...

    @overload
    @staticmethod
    def create(stream: typing.IO[bytes], fontData: IFontData, fontName: str, /) -> OpenTypeReader: ...

    @staticmethod
    def create(stream: typing.IO[bytes], data: PhysicalFontData | IFontData, fontName: str = ..., /) -> OpenTypeReader:
        from aspose.foundation.fonts.ttc.ttcopentypereader import TtcOpenTypeReader

        if fontName is ...:
            if data.is_ttc:
                return TtcOpenTypeReader(stream, data)
            return OpenTypeReader(stream)
        ttc_reader = TtcOpenTypeReader(stream, TtcPhysicalFontData(data, -1, fontName))
        is_ttc = ttc_reader.try_read_header()
        stream.seek(0)
        return ttc_reader if is_ttc else OpenTypeReader(stream)

    @property
    def cvt(self) -> CvtTable:
        if self.__cvt is None:
            self.__cvt = self.read_cvt()
        return self.__cvt

    def get_table_data(self, tag: str) -> list[int]:
        return self.sfnt_reader.read_table(tag) if self.contains_table(tag) else None

    def get_updated_font_data(self) -> PhysicalFontData:
        return None

    @property
    def head(self) -> FontHeader:
        if self.__head is None:
            self.sfnt_reader.seek_to_table(opentypetabletag.Head)
            self.__head = FontHeader.read(self.binary_reader)
        return self.__head

    @property
    def hhea(self) -> HorizontalHeader:
        if self.__hhea is None:
            self.__hhea = self.read_hhea()
        return self.__hhea

    @property
    def hmtx(self) -> HorizontalMetrics:
        if self.__hmtx is None:
            self.__hmtx = self.read_hmtx()
        return self.__hmtx

    @property
    def invalid_data_message(self) -> str:
        return "The file is not recognized as a valid font."

    @property
    def maxp(self) -> MaximumProfile:
        if self.__maxp is None:
            self.sfnt_reader.seek_to_table(opentypetabletag.Maxp)
            self.__maxp = MaximumProfile(self.binary_reader)
        return self.__maxp

    @property
    def name(self) -> TTFontNames:
        if self.__name is None:
            self.sfnt_reader.seek_to_table(opentypetabletag.Name)
            self.__name = TTFontNames.read(self.binary_reader)
        return self.__name

    @property
    def os_2(self) -> FontMetrics:
        if self.__os_2 is None:
            self.__os_2 = self.read_os_2()
        return self.__os_2

    @property
    def post(self) -> PostScript:
        if self.__post is None:
            self.__post = self.read_post()
        return self.__post

    def read_cvt(self) -> CvtTable:
        if not self.contains_table(opentypetabletag.Cvt):
            return None
        self.sfnt_reader.seek_to_table(opentypetabletag.Cvt)
        return CvtTable.read(self.binary_reader, self.sfnt_reader.table_record_entries[opentypetabletag.Cvt].Length)

    def read_header(self) -> None:
        if not self.try_read_header():
            raise InvalidOperationException(self.invalid_data_message)

    def read_hhea(self) -> HorizontalHeader:
        self.sfnt_reader.seek_to_table(opentypetabletag.Hhea)
        return HorizontalHeader(self.binary_reader)

    def read_hmtx(self) -> HorizontalMetrics:
        number_of_h_metrics = self.hhea.NumberOfHMetrics
        num_glyphs = self.maxp.NumGlyphs
        self.sfnt_reader.seek_to_table(opentypetabletag.Hmtx)
        return HorizontalMetrics.read(self.binary_reader, number_of_h_metrics, num_glyphs)

    def read_os_2(self) -> FontMetrics:
        self.sfnt_reader.seek_to_table(opentypetabletag.Os2)
        return FontMetrics(self.binary_reader)

    def read_post(self) -> PostScript:
        self.sfnt_reader.seek_to_table(opentypetabletag.Post)
        return PostScript(self.binary_reader, self.sfnt_reader.table_record_entries[opentypetabletag.Post].Length)

    def read_vhea(self) -> VerticalHeader:
        if not self.contains_table(opentypetabletag.Vhea):
            return None
        self.sfnt_reader.seek_to_table(opentypetabletag.Vhea)
        return VerticalHeader(self.binary_reader)

    def read_vmtx(self) -> VerticalMetrics:
        if not self.contains_table(opentypetabletag.Vhea) or not self.contains_table(opentypetabletag.Vmtx):
            return None
        number_of_v_metrics = self.vhea.NumberOfVMetrics
        num_glyphs = self.maxp.NumGlyphs
        self.sfnt_reader.seek_to_table(opentypetabletag.Vmtx)
        return VerticalMetrics(self.binary_reader, number_of_v_metrics, num_glyphs)

    @property
    def sfnt_reader(self) -> SfntReader:
        return self.__sfnt_reader

    def try_read_header(self) -> bool:
        if self.__is_initialized:
            return True

        self.__is_initialized = True
        if not self.sfnt_reader.try_read_header():
            return False

        # Check TrueType tables.
        if self.contains_table(opentypetabletag.Glyf) and self.contains_table(opentypetabletag.Loca):
            return True

        # Check CFF tables.
        if self.contains_table(opentypetabletag.Cff):
            return True

        # There also may be bitmap fonts which we do not support for now.
        return False

    @property
    def vhea(self) -> VerticalHeader:
        if self.__vhea is None:
            self.__vhea = self.read_vhea()
        return self.__vhea

    @property
    def vmtx(self) -> VerticalMetrics:
        if self.__vmtx is None:
            self.__vmtx = self.read_vmtx()
        return self.__vmtx