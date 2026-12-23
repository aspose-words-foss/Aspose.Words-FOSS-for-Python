from __future__ import annotations
import math
import struct
import uuid
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.foundation.fonts.truetype.fontcodepageranges import FontCodepageRanges
    from aspose.foundation.fonts.truetype.fontfstype import FontFsType
    from aspose.foundation.fonts.truetype.fontfstypepermissions import FontFsTypePermissions
    from aspose.foundation.fonts.fontlinemeasurements import FontLineMeasurements
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.fonts.truetype.fontunicoderanges import FontUnicodeRanges
    from aspose.foundation.fonts.ifilefontdata import IFileFontData
    from aspose.foundation.fonts.ifontdata import IFontData
    from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
    from aspose.foundation.fonts.truetype.ttglyphhashtable import TTGlyphHashtable
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FontFsTypePermissions = _lazy_import(globals(), 'FontFsTypePermissions', 'aspose.foundation.fonts.truetype.fontfstypepermissions', 'FontFsTypePermissions')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    IFileFontData = _lazy_import(globals(), 'IFileFontData', 'aspose.foundation.fonts.ifilefontdata', 'IFileFontData')


def _to_float32(value: float) -> float:
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _fdiv(a: float, b: float) -> float:
    # C# float division: a zero divisor gives an infinity or NaN, not an error
    if b != 0:
        return a / b
    if math.isnan(a) or a == 0:
        return math.nan
    return math.copysign(math.inf, a) * math.copysign(1.0, b)


class TTFont:
    __separator: str = '-'

    def __init__(self) -> None:
        self.__tt_font_key: str = None
        self.__avg_char_width: int = 0
        self.__cap_height: int = 0
        self.__codepage_ranges: FontCodepageRanges = None
        self.__em_height: int = 0
        self.__family_name: str = None
        self.__fs_type: FontFsType = None
        self.__full_font_name: str = None
        self.__glyphs: TTGlyphHashtable = None
        self.__is_cff: bool = False
        self.__is_cjk_metrics: bool = False
        self.__is_colored: bool = False
        self.__is_monospaced: bool = False
        self.__is_symbolic: bool = False
        self.__italic_angle: float = 0.0
        self.__office_line_measurements: FontLineMeasurements = None
        self.__physical_data: PhysicalFontData = None
        self.__postscript_name: str = None
        self.__strikeout_position: int = 0
        self.__strikeout_size: int = 0
        self.__style: FontStyle = FontStyle(0)
        self.__sub_family_name: str = None
        self.__subscript_offset: int = 0
        self.__subscript_size: int = 0
        self.__superscript_offset: int = 0
        self.__superscript_size: int = 0
        self.__typo_line_measurements: FontLineMeasurements = None
        self.__underline_position: int = 0
        self.__underline_thickness: int = 0
        self.__unicode_ranges: FontUnicodeRanges = None
        self.__use_typo_metrics: bool = False
        self.__version_string: str = None
        self.__weight_class: int = 0
        self.__win_line_measurements: FontLineMeasurements = None
        self.__x_height: int = 0
        self.__x_max: int = 0
        self.__x_min: int = 0
        self.__y_max: int = 0
        self.__y_min: int = 0

    @property
    def ascent(self) -> int:
        return self.office_line_measurements.ascent

    @property
    def avg_char_width(self) -> int:
        return self.__avg_char_width

    @avg_char_width.setter
    def avg_char_width(self, value: int) -> None:
        self.__avg_char_width = value

    @overload
    @staticmethod
    def build_font_key(keyParams: list[str], /) -> str: ...
    @overload
    @staticmethod
    def build_font_key(keyParam1: str, keyParam2: str, /) -> str: ...
    @staticmethod
    def build_font_key(keyParams: list[str] | str, keyParam2: str = ..., /) -> str:
        if keyParam2 is ...:
            builder = StringBuilder()
            for i in range(len(keyParams)):
                builder.append(keyParams[i] or '')
                if i < len(keyParams) - 1:
                    builder.append(TTFont.__separator)
            return builder.to_string()
        return (keyParams or '') + TTFont.__separator + (keyParam2 or '')

    @property
    def cap_height(self) -> int:
        return self.__cap_height

    @cap_height.setter
    def cap_height(self, value: int) -> None:
        self.__cap_height = value

    @property
    def cell_height(self) -> int:
        return self.ascent + self.descent

    @property
    def codepage_ranges(self) -> FontCodepageRanges:
        return self.__codepage_ranges

    @codepage_ranges.setter
    def codepage_ranges(self, value: FontCodepageRanges) -> None:
        self.__codepage_ranges = value

    def create_file_name_for_embedded_font(self) -> str:
        guid_bytes: list[int] = [0] * 16
        arrayutil.write_u_int_32_to_byte_array(hash(self.family_name) & 0xFFFFFFFF, guid_bytes, 0)
        arrayutil.write_u_int_32_to_byte_array(int(self.style) & 0xFFFFFFFF, guid_bytes, 4)
        arrayutil.write_u_int_32_to_byte_array(hash(self.full_font_name) & 0xFFFFFFFF, guid_bytes, 8)
        guid_name = str(uuid.UUID(bytes_le=bytes(guid_bytes)))
        ext = "otf" if self.is_cff else "ttf"
        return f"{guid_name}.{ext}"

    @property
    def data(self) -> IFontData:
        return self.physical_data.file_data

    @property
    def descent(self) -> int:
        return self.office_line_measurements.descent

    def design_units_to_points(self, designUnits: float, fontSize: float) -> float:
        factor = _to_float32(_fdiv(self.em_height, fontSize))
        return _to_float32(_fdiv(designUnits, factor))

    @property
    def em_height(self) -> int:
        return self.__em_height

    @em_height.setter
    def em_height(self, value: int) -> None:
        self.__em_height = value

    @property
    def family_name(self) -> str:
        return self.__family_name

    @family_name.setter
    def family_name(self, value: str) -> None:
        self.__family_name = value

    @property
    def file_name(self) -> str:
        if self.physical_data is None:
            return None
        file_font_data = self.physical_data.file_data
        if isinstance(file_font_data, IFileFontData):
            return file_font_data.file_name
        return self.create_file_name_for_embedded_font()

    @property
    def fs_type(self) -> FontFsType:
        return self.__fs_type

    @fs_type.setter
    def fs_type(self, value: FontFsType) -> None:
        self.__fs_type = value

    @property
    def full_font_name(self) -> str:
        return self.__full_font_name

    @full_font_name.setter
    def full_font_name(self, value: str) -> None:
        self.__full_font_name = value

    def get_char_advance_height_design_units(self, c: int) -> int:
        return self.glyphs.fetch_glyph_by_char_code(c).advance_height

    def get_char_advance_width_design_units(self, c: int) -> int:
        return self.glyphs.fetch_glyph_by_char_code(c).advance_width

    @property
    def glyphs(self) -> TTGlyphHashtable:
        return self.__glyphs

    @glyphs.setter
    def glyphs(self, value: TTGlyphHashtable) -> None:
        self.__glyphs = value

    @property
    def is_bold(self) -> bool:
        return (self.style & FontStyle.Bold) != 0

    @property
    def is_cff(self) -> bool:
        return self.__is_cff

    @is_cff.setter
    def is_cff(self, value: bool) -> None:
        self.__is_cff = value

    @property
    def is_cjk_metrics(self) -> bool:
        return self.__is_cjk_metrics

    @is_cjk_metrics.setter
    def is_cjk_metrics(self, value: bool) -> None:
        self.__is_cjk_metrics = value

    @property
    def is_colored(self) -> bool:
        return self.__is_colored

    @is_colored.setter
    def is_colored(self, value: bool) -> None:
        self.__is_colored = value

    @property
    def is_embedded(self) -> bool:
        return self.data.is_embedded

    @property
    def is_italic(self) -> bool:
        return (self.style & FontStyle.Italic) != 0

    @property
    def is_monospaced(self) -> bool:
        return self.__is_monospaced

    @is_monospaced.setter
    def is_monospaced(self, value: bool) -> None:
        self.__is_monospaced = value

    @property
    def is_print_preview(self) -> bool:
        return self.fs_type.permissions == FontFsTypePermissions.PrintAndPreview

    @property
    def is_symbolic(self) -> bool:
        return self.__is_symbolic

    @is_symbolic.setter
    def is_symbolic(self, value: bool) -> None:
        self.__is_symbolic = value

    @property
    def is_ttc(self) -> bool:
        return self.physical_data.is_ttc

    @property
    def italic_angle(self) -> float:
        return self.__italic_angle

    @italic_angle.setter
    def italic_angle(self, value: float) -> None:
        self.__italic_angle = value

    @property
    def line_spacing(self) -> int:
        return self.office_line_measurements.line_spacing

    @property
    def office_line_measurements(self) -> FontLineMeasurements:
        return self.__office_line_measurements

    @office_line_measurements.setter
    def office_line_measurements(self, value: FontLineMeasurements) -> None:
        self.__office_line_measurements = value

    @property
    def physical_data(self) -> PhysicalFontData:
        return self.__physical_data

    @physical_data.setter
    def physical_data(self, value: PhysicalFontData) -> None:
        self.__physical_data = value

    @property
    def postscript_name(self) -> str:
        return self.__postscript_name

    @postscript_name.setter
    def postscript_name(self, value: str) -> None:
        self.__postscript_name = value

    @property
    def strikeout_position(self) -> int:
        return self.__strikeout_position

    @strikeout_position.setter
    def strikeout_position(self, value: int) -> None:
        self.__strikeout_position = value

    @property
    def strikeout_size(self) -> int:
        return self.__strikeout_size

    @strikeout_size.setter
    def strikeout_size(self, value: int) -> None:
        self.__strikeout_size = value

    @property
    def style(self) -> FontStyle:
        return self.__style

    @style.setter
    def style(self, value: FontStyle) -> None:
        self.__style = value

    @property
    def sub_family_name(self) -> str:
        return self.__sub_family_name

    @sub_family_name.setter
    def sub_family_name(self, value: str) -> None:
        self.__sub_family_name = value

    @property
    def subscript_offset(self) -> int:
        return self.__subscript_offset

    @subscript_offset.setter
    def subscript_offset(self, value: int) -> None:
        self.__subscript_offset = value

    @property
    def subscript_size(self) -> int:
        return self.__subscript_size

    @subscript_size.setter
    def subscript_size(self, value: int) -> None:
        self.__subscript_size = value

    @property
    def superscript_offset(self) -> int:
        return self.__superscript_offset

    @superscript_offset.setter
    def superscript_offset(self, value: int) -> None:
        self.__superscript_offset = value

    @property
    def superscript_size(self) -> int:
        return self.__superscript_size

    @superscript_size.setter
    def superscript_size(self, value: int) -> None:
        self.__superscript_size = value

    @property
    def tt_font_key(self) -> str:
        if not stringutil.has_chars(self.__tt_font_key or ''):
            self.__tt_font_key = TTFont.build_font_key(
                [self.full_font_name, self.family_name, formatterpal.int_to_str(int(self.style))])
        return self.__tt_font_key

    @property
    def typo_line_measurements(self) -> FontLineMeasurements:
        return self.__typo_line_measurements

    @typo_line_measurements.setter
    def typo_line_measurements(self, value: FontLineMeasurements) -> None:
        self.__typo_line_measurements = value

    @property
    def underline_position(self) -> int:
        return self.__underline_position

    @underline_position.setter
    def underline_position(self, value: int) -> None:
        self.__underline_position = value

    @property
    def underline_thickness(self) -> int:
        return self.__underline_thickness

    @underline_thickness.setter
    def underline_thickness(self, value: int) -> None:
        self.__underline_thickness = value

    @property
    def unicode_ranges(self) -> FontUnicodeRanges:
        return self.__unicode_ranges

    @unicode_ranges.setter
    def unicode_ranges(self, value: FontUnicodeRanges) -> None:
        self.__unicode_ranges = value

    @property
    def use_typo_metrics(self) -> bool:
        return self.__use_typo_metrics

    @use_typo_metrics.setter
    def use_typo_metrics(self, value: bool) -> None:
        self.__use_typo_metrics = value

    @property
    def version_string(self) -> str:
        return self.__version_string

    @version_string.setter
    def version_string(self, value: str) -> None:
        self.__version_string = value

    @property
    def weight_class(self) -> int:
        return self.__weight_class

    @weight_class.setter
    def weight_class(self, value: int) -> None:
        self.__weight_class = value

    @property
    def win_line_measurements(self) -> FontLineMeasurements:
        return self.__win_line_measurements

    @win_line_measurements.setter
    def win_line_measurements(self, value: FontLineMeasurements) -> None:
        self.__win_line_measurements = value

    @property
    def x_height(self) -> int:
        return self.__x_height

    @x_height.setter
    def x_height(self, value: int) -> None:
        self.__x_height = value

    @property
    def x_max(self) -> int:
        return self.__x_max

    @x_max.setter
    def x_max(self, value: int) -> None:
        self.__x_max = value

    @property
    def x_min(self) -> int:
        return self.__x_min

    @x_min.setter
    def x_min(self, value: int) -> None:
        self.__x_min = value

    @property
    def y_max(self) -> int:
        return self.__y_max

    @y_max.setter
    def y_max(self, value: int) -> None:
        self.__y_max = value

    @property
    def y_min(self) -> int:
        return self.__y_min

    @y_min.setter
    def y_min(self, value: int) -> None:
        self.__y_min = value