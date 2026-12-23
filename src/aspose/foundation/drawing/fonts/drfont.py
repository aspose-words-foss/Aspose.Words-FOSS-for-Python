from __future__ import annotations
import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from dotnet.drawing import SizeF
    from dotnet.exceptions import ArgumentNullException
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.drawing.fonts.idrfontmetrics import IDrFontMetrics
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.drawing.fonts.ttfonthorizontalmetrics import TTFontHorizontalMetrics
    from aspose.foundation.drawing.fonts.ttfontverticalmetrics import TTFontVerticalMetrics
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    TTFontHorizontalMetrics = _lazy_import(globals(), 'TTFontHorizontalMetrics', 'aspose.foundation.drawing.fonts.ttfonthorizontalmetrics', 'TTFontHorizontalMetrics')
    TTFontVerticalMetrics = _lazy_import(globals(), 'TTFontVerticalMetrics', 'aspose.foundation.drawing.fonts.ttfontverticalmetrics', 'TTFontVerticalMetrics')


def _to_int32(value: float) -> int:
    # C# (int) cast of a float: truncates toward zero, saturates, NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _round_away_from_zero(value: float) -> float:
    # Math.Round(value, MidpointRounding.AwayFromZero)
    fraction, whole = math.modf(value)
    if abs(fraction) >= 0.5:
        whole += math.copysign(1.0, value)
    return whole


def _int_divide(dividend: int, divisor: int) -> int:
    # C# integer division truncates toward zero; Python's // floors.
    quotient = abs(dividend) // abs(divisor)
    return quotient if (dividend < 0) == (divisor < 0) else -quotient


def _divide_float(dividend: float, divisor: float) -> float:
    # C# float division does not throw: a zero divisor gives infinity or NaN.
    if divisor != 0:
        return dividend / divisor
    if dividend != dividend or dividend == 0:
        return math.nan
    sign = math.copysign(1.0, dividend) * math.copysign(1.0, divisor)
    return math.copysign(math.inf, sign)


def _to_float32(value: float) -> float:
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


class DrFont:
    __small_caps_size_factor: float = 0.8
    __script_factor: float = 0.6
    __min_font_size_half_points: int = 2
    __space_char_code: int = 32

    @overload
    def __init__(self, sizePoints: float, requestedStyle: FontStyle, trueTypeFont: TTFont, isVertical: bool, /) -> None: ...
    @overload
    def __init__(self, sizePoints: float, requestedStyle: FontStyle, trueTypeFont: TTFont, isVertical: bool, isSmallCaps: bool, isSuperscript: bool, isSubscript: bool, /) -> None: ...
    def __init__(self, sizePoints: float, requestedStyle: FontStyle, trueTypeFont: TTFont, isVertical: bool, isSmallCaps: bool = ..., isSuperscript: bool = ..., isSubscript: bool = ..., /) -> None:
        # An argument the caller left out arrives as `...`; the C# passes false.
        if isSmallCaps is ...:
            isSmallCaps = False
        if isSuperscript is ...:
            isSuperscript = False
        if isSubscript is ...:
            isSubscript = False
        self.__cell_height_lis: int = -1
        self.__line_spacing_lis: int = -1
        self.__ascent_lis: int = -1
        self.__descent_lis: int = -1
        self.__metrics: IDrFontMetrics | None = None
        if trueTypeFont is None:
            raise ArgumentNullException("trueTypeFont")
        self.__tt_font: TTFont = trueTypeFont
        self.__requested_style: FontStyle = requestedStyle
        self.__is_vertical: bool = isVertical
        self.__half_avg_char_width_to_space_width: float = _divide_float(
            trueTypeFont.avg_char_width / 2.0,
            trueTypeFont.get_char_advance_width_design_units(DrFont.__space_char_code))
        if isSmallCaps or isSuperscript or isSubscript:
            size_points = self.get_render_size(sizePoints, isSmallCaps, isSuperscript, isSubscript)
        else:
            size_points = float(sizePoints)
        self.__size_points: float = size_points

    @property
    def metrics(self) -> IDrFontMetrics:
        # If no metrics has been assigned, default to the TTF metrics.
        if self.__metrics is None:
            if self.__is_vertical:
                self.__metrics = TTFontVerticalMetrics(self.__tt_font, self.__size_points)
            else:
                self.__metrics = TTFontHorizontalMetrics(self.__tt_font, self.__size_points)
        return self.__metrics

    @property
    def ascent_lis(self) -> int:
        if self.__ascent_lis == -1:
            self.__ascent_lis = convertutilcore.point_to_li(self.ascent_points)
        return self.__ascent_lis

    @property
    def ascent_points(self) -> float:
        return self.metrics.ascent_points

    @property
    def ascent_raw_points(self) -> float:
        return self.metrics.ascent_raw_points

    @property
    def ascent_suppressed_top_spacing_wp_points(self) -> float:
        return _to_float32(_to_float32(self.size_points + 2.0) - self.descent_points)

    @property
    def cell_height_lis(self) -> int:
        if self.__cell_height_lis == -1:
            self.__cell_height_lis = self.ascent_lis + self.descent_lis
        return self.__cell_height_lis

    @property
    def cell_height_points(self) -> float:
        return _to_float32(self.ascent_points + self.descent_points)

    @property
    def descent_lis(self) -> int:
        if self.__descent_lis == -1:
            self.__descent_lis = convertutilcore.point_to_li(self.descent_points)
        return self.__descent_lis

    @property
    def descent_points(self) -> float:
        return self.metrics.descent_points

    @property
    def descent_raw_points(self) -> float:
        return self.metrics.descent_raw_points

    def design_units_to_half_points_rounded(self, designUnits: int, halfPoints: int) -> int:
        return _to_int32(_round_away_from_zero(self.__tt_font.design_units_to_points(designUnits, halfPoints)))

    @property
    def family_name(self) -> str:
        return self.__tt_font.family_name

    def get_char_width_points(self, c: int) -> float:
        return self.metrics.get_char_width_points(c, self.__size_points)

    def get_render_size(self, sizePoints: float, isSmallCaps: bool, isSuperscript: bool, isSubscript: bool) -> float:
        # 1) Normal | (SmallCaps & !isLower)                   = 1
        # 2) SmallCaps & Lower                                 = *SmallCapsSizeFactor
        # 3) Subscript | Superscript                           = *SubscriptSizeFactor
        # 4) SmallCaps & Lower & (Subscript | Superscript)     = *SmallCapsSizeFactor *SubscriptSizeFactor

        # We use half points because Word rounds this way.
        result = float(convertutilcore.point_to_half_point(sizePoints))

        superscript_factor = self.superscipt_factor
        subscript_factor = self.subscript_factor

        if isSuperscript or isSubscript:
            if self.is_regular_script_scaling_applicable(_to_int32(result)):
                if isSuperscript:
                    result = result * superscript_factor
                elif isSubscript:
                    result = result * subscript_factor
            else:
                result = result * DrFont.__script_factor
                if result < DrFont.__min_font_size_half_points:
                    result = float(DrFont.__min_font_size_half_points)

        if isSmallCaps:
            result = result * DrFont.__small_caps_size_factor

        # WORDSNET-3751 It seems that MS Word performs rounding to half points after applying size factor.
        return float(convertutilcore.half_point_to_point(_to_int32(_round_away_from_zero(result))))

    def get_text_size_points(self, text: str) -> SizeF:
        return SizeF(self.get_text_width_points(text), self.cell_height_points)

    def get_text_width_points(self, text: str) -> float:
        return self.metrics.get_text_width_points(text, self.__size_points)

    @property
    def half_avg_char_width_to_space_width(self) -> float:
        return self.__half_avg_char_width_to_space_width

    @property
    def internal_leading_points(self) -> float:
        return _to_float32(_to_float32(self.ascent_points + self.descent_points) - self.size_points)

    @property
    def is_cjk_supported(self) -> bool:
        return self.__tt_font.is_cjk_metrics

    def is_regular_script_scaling_applicable(self, fontSize: int) -> bool:
        one_half = _int_divide(fontSize, 2)
        one_forth = _int_divide(fontSize, 4)
        three_forth = one_half + one_forth
        one_third = _int_divide(fontSize, 3) + 1

        superscript_size = self.design_units_to_half_points_rounded(self.superscript_size, fontSize)
        subscript_size = self.design_units_to_half_points_rounded(self.subscript_size, fontSize)
        superscript_offset = self.design_units_to_half_points_rounded(self.superscript_offset, fontSize)
        subscript_offset = self.design_units_to_half_points_rounded(self.subscript_offset, fontSize)

        return ((one_third <= superscript_size and superscript_size <= fontSize) and
                (one_third <= subscript_size and subscript_size <= fontSize) and
                (0 <= subscript_offset and subscript_offset <= one_half) and
                (one_forth <= superscript_offset and superscript_offset <= three_forth))

    @property
    def is_simulate_bold(self) -> bool:
        return (self.__requested_style & FontStyle.Bold) != 0 and not self.__tt_font.is_bold

    @property
    def line_spacing_lis(self) -> int:
        if self.__line_spacing_lis == -1:
            self.__line_spacing_lis = convertutilcore.point_to_li(self.line_spacing_points)
        return self.__line_spacing_lis

    @property
    def line_spacing_points(self) -> float:
        return self.metrics.line_spacing_points

    @property
    def requested_style(self) -> FontStyle:
        return self.__requested_style

    @property
    def size_points(self) -> float:
        return self.__size_points

    @property
    def subscript_factor(self) -> float:
        return _divide_float(float(self.subscript_size), self.__tt_font.em_height)

    @property
    def subscript_offset(self) -> int:
        return self.__tt_font.subscript_offset

    @property
    def subscript_size(self) -> int:
        return self.__tt_font.subscript_size

    @property
    def superscipt_factor(self) -> float:
        return _divide_float(float(self.superscript_size), self.__tt_font.em_height)

    @property
    def superscript_offset(self) -> int:
        return self.__tt_font.superscript_offset

    @property
    def superscript_size(self) -> int:
        return self.__tt_font.superscript_size