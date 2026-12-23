from __future__ import annotations
import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import encodingutil
    from aspose.foundation.fonts import fontutil
    from aspose.foundation.fonts.truetype import opentypetabletag
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts.characterreplacerbase import CharacterReplacerBase
    from aspose.foundation.fonts.controlcharacterreplacer import ControlCharacterReplacer
    from aspose.foundation.fonts.filefontdata import FileFontData
    from aspose.foundation.fonts.truetype.fontheader import FontHeader
    from aspose.foundation.fonts.fontlinemeasurements import FontLineMeasurements
    from aspose.foundation.fonts.truetype.fontmetrics import FontMetrics
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.fonts.memoryfontdata import MemoryFontData
    from aspose.foundation.fonts.truetype.opentypereader import OpenTypeReader
    from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
    from aspose.foundation.fonts.symbolcharacterreplacer import SymbolCharacterReplacer
    from aspose.foundation.fonts.ttc.ttcphysicalfontdata import TtcPhysicalFontData
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.fonts.truetype.ttglyphcoloredinfo import TTGlyphColoredInfo
    from aspose.foundation.fonts.truetype.ttglyphcoloredlayer import TTGlyphColoredLayer
    from aspose.foundation.fonts.win1252puacharacterreplacer import Win1252PuaCharacterReplacer
else:
    encodingutil = _lazy_import(globals(), 'encodingutil', 'aspose.foundation.base', 'encodingutil')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    opentypetabletag = _lazy_import(globals(), 'opentypetabletag', 'aspose.foundation.fonts.truetype', 'opentypetabletag')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ControlCharacterReplacer = _lazy_import(globals(), 'ControlCharacterReplacer', 'aspose.foundation.fonts.controlcharacterreplacer', 'ControlCharacterReplacer')
    FileFontData = _lazy_import(globals(), 'FileFontData', 'aspose.foundation.fonts.filefontdata', 'FileFontData')
    FontLineMeasurements = _lazy_import(globals(), 'FontLineMeasurements', 'aspose.foundation.fonts.fontlinemeasurements', 'FontLineMeasurements')
    MemoryFontData = _lazy_import(globals(), 'MemoryFontData', 'aspose.foundation.fonts.memoryfontdata', 'MemoryFontData')
    OpenTypeReader = _lazy_import(globals(), 'OpenTypeReader', 'aspose.foundation.fonts.truetype.opentypereader', 'OpenTypeReader')
    PhysicalFontData = _lazy_import(globals(), 'PhysicalFontData', 'aspose.foundation.fonts.physicalfontdata', 'PhysicalFontData')
    SymbolCharacterReplacer = _lazy_import(globals(), 'SymbolCharacterReplacer', 'aspose.foundation.fonts.symbolcharacterreplacer', 'SymbolCharacterReplacer')
    TtcPhysicalFontData = _lazy_import(globals(), 'TtcPhysicalFontData', 'aspose.foundation.fonts.ttc.ttcphysicalfontdata', 'TtcPhysicalFontData')
    TTFont = _lazy_import(globals(), 'TTFont', 'aspose.foundation.fonts.truetype.ttfont', 'TTFont')
    TTGlyphColoredInfo = _lazy_import(globals(), 'TTGlyphColoredInfo', 'aspose.foundation.fonts.truetype.ttglyphcoloredinfo', 'TTGlyphColoredInfo')
    TTGlyphColoredLayer = _lazy_import(globals(), 'TTGlyphColoredLayer', 'aspose.foundation.fonts.truetype.ttglyphcoloredlayer', 'TTGlyphColoredLayer')
    Win1252PuaCharacterReplacer = _lazy_import(globals(), 'Win1252PuaCharacterReplacer', 'aspose.foundation.fonts.win1252puacharacterreplacer', 'Win1252PuaCharacterReplacer')


class TTFontBuilder:
    def __init__(self, reader: OpenTypeReader, fontData: PhysicalFontData) -> None:
        self.__reader: OpenTypeReader = reader
        self.__font_data: PhysicalFontData = fontData

    def build_font(self, font: TTFont) -> None:
        font.is_cff = self.__reader.contains_table(opentypetabletag.Cff)
        font.em_height = self.__reader.head.UnitsPerEm
        font.x_min = self.__reader.head.XMin
        font.y_min = self.__reader.head.YMin
        font.x_max = self.__reader.head.XMax
        font.y_max = self.__reader.head.YMax

        # Store required names in the object that we are building.
        self.set_font_names(font)

        # See description in the TTFont remarks.
        font.typo_line_measurements = self.get_typo_line_measurements()
        font.win_line_measurements = self.get_win_line_measurements()
        font.use_typo_metrics = self.__reader.os_2.use_typo_metrics
        font.office_line_measurements = (
            font.typo_line_measurements
            if self.__reader.os_2.use_typo_metrics
            else font.win_line_measurements
        )

        # Taken this from iTextSharp.
        font.italic_angle = float(
            -math.atan2(self.__reader.hhea.CaretSlopeRun, self.__reader.hhea.CaretSlopeRise) * 180 / math.pi
        )

        font.strikeout_size = self.__reader.os_2.yStrikeoutSize
        font.strikeout_position = self.__reader.os_2.yStrikeoutPosition
        font.subscript_size = self.__reader.os_2.ySubscriptYSize
        font.subscript_offset = self.__reader.os_2.ySubscriptYOffset
        font.superscript_size = self.__reader.os_2.ySuperscriptYSize
        font.superscript_offset = self.__reader.os_2.ySuperscriptYOffset
        font.style = TTFontBuilder.select_font_style(
            self.__reader.os_2, self.__reader.head, font.family_name
        )
        font.weight_class = self.__reader.os_2.usWeightClass
        font.cap_height = self.__reader.os_2.sCapHeight
        font.x_height = self.__reader.os_2.sxHeight
        font.avg_char_width = self.__reader.os_2.xAvgCharWidth
        font.underline_position = self.__reader.post.UnderlinePosition
        font.underline_thickness = self.__reader.post.UnderlineThickness
        font.fs_type = self.__reader.os_2.fsType
        font.unicode_ranges = self.__reader.os_2.ulUnicodeRanges
        font.codepage_ranges = self.__reader.os_2.ulCodePageRanges
        font.is_monospaced = fontutil.is_monospaced_font(font.family_name)

        # It seems that MS Word uses both these flags when decide to use or not symbol charset.
        font.is_symbolic = (
            self.__reader.cmap.is_symbol_encoding
            or self.__reader.os_2.ulCodePageRanges.is_symbol_charset_used
        )

        font.glyphs = self.__reader.cmap.build_glyphs(
            self.__reader.hmtx, self.__reader.vmtx, self.__reader.maxp.NumGlyphs
        )
        font.glyphs.replacers = self.get_font_character_replacers(font)
        self.process_colored_glyphs(font)

        font.is_cjk_metrics = self.__reader.os_2.ulCodePageRanges.is_cjk_metrics

    @staticmethod
    def get_are_glyph_widths_equal(font: TTFont, charCode1: int, charCode2: int) -> bool:
        glyph1 = font.glyphs.get_glyph_by_char_code(charCode1)
        glyph2 = font.glyphs.get_glyph_by_char_code(charCode2)

        return (
            glyph1 is not None
            and glyph2 is not None
            and glyph1.advance_width == glyph2.advance_width
        )

    def get_font_character_replacers(self, font: TTFont) -> list[CharacterReplacerBase]:
        result: list[CharacterReplacerBase] = []

        if font.is_symbolic:
            result.append(SymbolCharacterReplacer())
            result.append(Win1252PuaCharacterReplacer())

        # Control chars
        result.append(ControlCharacterReplacer())

        return result

    def get_typo_line_measurements(self) -> FontLineMeasurements:
        return FontLineMeasurements(
            self.__reader.os_2.sTypoAscender,
            -self.__reader.os_2.sTypoDescender,
            self.__reader.os_2.sTypoAscender
            - self.__reader.os_2.sTypoDescender
            + self.__reader.os_2.sTypoLineGap,
        )

    def get_win_line_measurements(self) -> FontLineMeasurements:
        # These calculations are taken from http://www.microsoft.com/typography/otspec/recom.htm
        external_leading = max(
            0,
            self.__reader.hhea.LineGap
            - (
                (self.__reader.os_2.usWinAscent + self.__reader.os_2.usWinDescent)
                - (self.__reader.hhea.Ascender - self.__reader.hhea.Descender)
            ),
        )

        return FontLineMeasurements(
            self.__reader.os_2.usWinAscent,
            self.__reader.os_2.usWinDescent,
            self.__reader.os_2.usWinAscent + self.__reader.os_2.usWinDescent + external_leading,
        )

    def process_colored_glyphs(self, font: TTFont) -> None:
        if not self.__reader.contains_table(opentypetabletag.Colr):
            return
        if not self.__reader.contains_table(opentypetabletag.Cpal):
            return

        font.is_colored = True

        for glyph_record in self.__reader.colr.glyph_records:
            layers: list[TTGlyphColoredLayer] = []
            for i in range(glyph_record.NumLayers):
                layer_index = glyph_record.FirstLayerIndex + i
                layer_records = self.__reader.colr.layer_records
                if not 0 <= layer_index < len(layer_records):
                    raise IndexError(f"Index {layer_index} is outside the bounds of the layer records.")
                layer_record = layer_records[layer_index]

                palette_index = layer_record.PaletteIndex
                palette_colors = self.__reader.cpal.palette_colors
                if not 0 <= palette_index < len(palette_colors):
                    raise IndexError(f"Index {palette_index} is outside the bounds of the palette colors.")
                color = palette_colors[palette_index]

                layers.append(TTGlyphColoredLayer(layer_record.GlyphId, color))

            glyph = font.glyphs.get_glyph_by_index(glyph_record.GlyphId)
            glyph.colored_info = TTGlyphColoredInfo(layers)

    def read_font_core(self) -> TTFont:
        self.__reader.read_header()
        font = TTFont()
        # Potentially, there are cases when TTC font data comes without a font index (like when loading a previous
        # version of font search info cache).
        # Update font data to actual one after reading a header.
        updated_font_data = self.__reader.get_updated_font_data()
        font.physical_data = updated_font_data if updated_font_data is not None else self.__font_data
        self.build_font(font)
        return font

    def set_font_names(self, font: TTFont) -> None:
        font.family_name = self.__reader.name.family_name
        font.sub_family_name = self.__reader.name.sub_family_name
        font.full_font_name = self.__reader.name.full_font_name
        font.version_string = self.__reader.name.version_string

        # WORDSNET-25211 PostScriptName may not be presented in font file but is required for some renderers.
        # In this case use full font name instead of PostScript name.
        font.postscript_name = (
            self.__reader.name.post_script_name
            if stringutil.has_chars(self.__reader.name.post_script_name)
            else self.__reader.name.full_font_name
        )

    @staticmethod
    def read(fontData: PhysicalFontData) -> TTFont:
        # Register encodings support if required.
        encodingutil.register_encodings()

        with fontData.file_data.open_stream() as stream:
            builder = TTFontBuilder(OpenTypeReader.create(stream, fontData), fontData)
            return builder.read_font_core()

    @overload
    @staticmethod
    def read_open_type(fileName: str, /) -> TTFont: ...

    @overload
    @staticmethod
    def read_open_type(fontData: list[int], /) -> TTFont: ...

    @staticmethod
    def read_open_type(fileName: str | list[int], /) -> TTFont:
        if isinstance(fileName, str):
            return TTFontBuilder.read(PhysicalFontData(FileFontData(fileName)))
        return TTFontBuilder.read(PhysicalFontData(MemoryFontData(fileName)))

    @staticmethod
    def read_ttc(fileName: str, fontName: str) -> TTFont:
        return TTFontBuilder.read(TtcPhysicalFontData(FileFontData(fileName), -1, fontName))

    @staticmethod
    def select_font_style(metrics: FontMetrics, header: FontHeader, familyName: str) -> FontStyle:
        return header.style if metrics.fsSelection == 0 else metrics.style