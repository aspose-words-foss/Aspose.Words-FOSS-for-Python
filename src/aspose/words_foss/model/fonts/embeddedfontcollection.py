from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts.embeddedopentype import eotfontfiler
    from aspose.foundation.fonts.memoryfontdata import MemoryFontData
    from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
    from aspose.foundation.fonts.truetype import ttfontfiler
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.fonts.truetype.ttfontbuilder import TTFontBuilder
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.fonts.embeddedfont import EmbeddedFont
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    eotfontfiler = _lazy_import(globals(), 'eotfontfiler', 'aspose.foundation.fonts.embeddedopentype', 'eotfontfiler')
    MemoryFontData = _lazy_import(globals(), 'MemoryFontData', 'aspose.foundation.fonts.memoryfontdata', 'MemoryFontData')
    PhysicalFontData = _lazy_import(globals(), 'PhysicalFontData', 'aspose.foundation.fonts.physicalfontdata', 'PhysicalFontData')
    ttfontfiler = _lazy_import(globals(), 'ttfontfiler', 'aspose.foundation.fonts.truetype', 'ttfontfiler')
    TTFontBuilder = _lazy_import(globals(), 'TTFontBuilder', 'aspose.foundation.fonts.truetype.ttfontbuilder', 'TTFontBuilder')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    EmbeddedFontFormat = _lazy_import(globals(), 'EmbeddedFontFormat', 'aspose.words_foss.model.fonts.embeddedfontformat', 'EmbeddedFontFormat')
    EmbeddedFontStyle = _lazy_import(globals(), 'EmbeddedFontStyle', 'aspose.words_foss.model.fonts.embeddedfontstyle', 'EmbeddedFontStyle')


def _checked(items: list, index: int) -> int:
    # C# indexing raises IndexOutOfRangeException; a negative index in Python would not.
    if not 0 <= index < len(items):
        raise IndexOutOfRangeException()
    return index


class EmbeddedFontCollection:
    __formats_quantity: int = 2
    __styles_quantity: int = 4

    def __init__(self) -> None:
        self.__embedded_fonts: list[list[EmbeddedFont]] = [
            [None] * self.__styles_quantity for _ in range(self.__formats_quantity)
        ]
        self.__is_embedded_data_parsed: bool = False
        self.__parsed_fonts_cache: list[TTFont] = [None] * self.__styles_quantity

    def add(self, font: EmbeddedFont) -> None:
        row = self.__embedded_fonts[_checked(self.__embedded_fonts, int(font.format))]
        row[_checked(row, int(font.style))] = font
        self.clear_parsed_fonts_cache()

    @staticmethod
    def can_join_subsets(subsets: list[TTFont], style1: EmbeddedFontStyle, style2: EmbeddedFontStyle) -> bool:
        sub1 = subsets[_checked(subsets, int(style1))]
        sub2 = subsets[_checked(subsets, int(style2))]

        if sub1 is None or sub2 is None:
            return False

        # When splitting subsets MW keeps source FullFontName and Style.
        return stringutil.equals_ignore_case(sub1.full_font_name, sub2.full_font_name) and sub1.style == sub2.style

    def clear_parsed_fonts_cache(self) -> None:
        self.__is_embedded_data_parsed = False
        for i in range(self.__styles_quantity):
            self.__parsed_fonts_cache[i] = None

    def clone(self) -> EmbeddedFontCollection:
        lhs = EmbeddedFontCollection()

        for format_index in range(len(self.__embedded_fonts)):
            source = self.__embedded_fonts[format_index]
            copied = list(source)
            lhs.__embedded_fonts[format_index] = copied

        lhs.clear_parsed_fonts_cache()

        return lhs

    def get(self, fontFormat: EmbeddedFontFormat, embeddedFontStyle: EmbeddedFontStyle) -> EmbeddedFont:
        row = self.__embedded_fonts[_checked(self.__embedded_fonts, int(fontFormat))]
        return row[_checked(row, int(embeddedFontStyle))]

    def get_fonts(self, fontFormat: EmbeddedFontFormat) -> list[EmbeddedFont]:
        return self.__embedded_fonts[_checked(self.__embedded_fonts, int(fontFormat))]

    def get_open_type_data(self, style: EmbeddedFontStyle) -> list[int]:
        font = self.get(EmbeddedFontFormat.OpenType, style)
        if font is not None and font.data is not None:
            return font.data

        font = self.get(EmbeddedFontFormat.EmbeddedOpenType, style)
        if font is not None and font.data is not None:
            return eotfontfiler.try_extract_open_type_from_eot(font.data)
        return None

    def get_tt_font(self, style: EmbeddedFontStyle) -> TTFont:
        self.parse_embedded_data()
        return self.__parsed_fonts_cache[_checked(self.__parsed_fonts_cache, int(style))]

    def get_tt_font_any_style(self) -> TTFont:
        self.parse_embedded_data()
        for font in self.__parsed_fonts_cache:
            if font is not None:
                return font
        return None

    def join_subsets(self, subsets: list[TTFont], baseStyle: EmbeddedFontStyle, *otherStyles: EmbeddedFontStyle) -> None:
        join_styles: list[EmbeddedFontStyle] = [baseStyle]
        for style in otherStyles:
            if self.can_join_subsets(subsets, baseStyle, style):
                join_styles.append(style)

        if len(join_styles) <= 1:
            return

        join_fonts: list[TTFont] = []
        for style in join_styles:
            join_fonts.append(subsets[_checked(subsets, int(style))])

        joined_font = ttfontfiler.join_embedded_subsets(join_fonts)

        self.__parsed_fonts_cache[_checked(self.__parsed_fonts_cache, int(baseStyle))] = joined_font
        for style in join_styles:
            self.__parsed_fonts_cache[_checked(self.__parsed_fonts_cache, int(style))] = joined_font

    def merge(self, srcEmbeddedFontCollection: EmbeddedFontCollection) -> None:

        for format_index in range(self.__formats_quantity):
            src_embedded_fonts_of_specific_format = srcEmbeddedFontCollection.__embedded_fonts[format_index]

            for style in range(self.__styles_quantity):
                src_embedded_font = src_embedded_fonts_of_specific_format[style]

                if src_embedded_font is None:
                    continue

                my_embedded_font = self.__embedded_fonts[format_index][style]

                if my_embedded_font is None or (my_embedded_font.is_subsetted and not src_embedded_font.is_subsetted):
                    # EmbeddedFont is immutable in concept and large enough to not want to clone it,
                    # so just assign reference.
                    self.__embedded_fonts[format_index][style] = src_embedded_font

        self.clear_parsed_fonts_cache()

    def parse_embedded_data(self) -> None:
        if self.__is_embedded_data_parsed:
            return

        self.__is_embedded_data_parsed = True

        subsets: list[TTFont] = [None] * self.__styles_quantity
        subsets[int(EmbeddedFontStyle.Regular)] = self.read_font(self.get_open_type_data(EmbeddedFontStyle.Regular))
        subsets[int(EmbeddedFontStyle.Bold)] = self.read_font(self.get_open_type_data(EmbeddedFontStyle.Bold))
        subsets[int(EmbeddedFontStyle.Italic)] = self.read_font(self.get_open_type_data(EmbeddedFontStyle.Italic))
        subsets[int(EmbeddedFontStyle.BoldItalic)] = self.read_font(self.get_open_type_data(EmbeddedFontStyle.BoldItalic))

        # In case of style simulation MW splits font subsets per style for some reason. We should join subsets
        # in order to process them properly.

        # All other styles could be simulated from regular style. Only BoldItalic style could be simulated from Bold or
        # Italic style.
        if subsets[int(EmbeddedFontStyle.Regular)] is not None:
            self.__parsed_fonts_cache[int(EmbeddedFontStyle.Regular)] = subsets[int(EmbeddedFontStyle.Regular)]
            self.join_subsets(
                subsets,
                EmbeddedFontStyle.Regular,
                EmbeddedFontStyle.Bold,
                EmbeddedFontStyle.Italic,
                EmbeddedFontStyle.BoldItalic,
            )

        if self.__parsed_fonts_cache[int(EmbeddedFontStyle.Bold)] is None and subsets[int(EmbeddedFontStyle.Bold)] is not None:
            self.__parsed_fonts_cache[int(EmbeddedFontStyle.Bold)] = subsets[int(EmbeddedFontStyle.Bold)]
            self.join_subsets(subsets, EmbeddedFontStyle.Bold, EmbeddedFontStyle.BoldItalic)

        if self.__parsed_fonts_cache[int(EmbeddedFontStyle.Italic)] is None and subsets[int(EmbeddedFontStyle.Italic)] is not None:
            self.__parsed_fonts_cache[int(EmbeddedFontStyle.Italic)] = subsets[int(EmbeddedFontStyle.Italic)]
            self.join_subsets(subsets, EmbeddedFontStyle.Italic, EmbeddedFontStyle.BoldItalic)

        if self.__parsed_fonts_cache[int(EmbeddedFontStyle.BoldItalic)] is None and subsets[int(EmbeddedFontStyle.BoldItalic)] is not None:
            self.__parsed_fonts_cache[int(EmbeddedFontStyle.BoldItalic)] = subsets[int(EmbeddedFontStyle.BoldItalic)]

    @staticmethod
    def read_font(fontBytes: list[int]) -> TTFont:
        if fontBytes is None:
            return None

        try:
            font_data = PhysicalFontData(MemoryFontData(fontBytes, None, True))
            return TTFontBuilder.read(font_data)
        except Exception:
            # If there are exceptions while parsing the font then simply return null.
            return None