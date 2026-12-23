from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.borders.linestyle import LineStyle
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')

if TYPE_CHECKING:
    from aspose.words_foss.model.borders.border import Border
    from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr


def _wrap32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _combine_hash(result: int, value: int) -> int:
    return _wrap32(_wrap32(result * 397) ^ _wrap32(value))


def _double_to_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


class Border_partial_part_1:
    @property
    def border_number(self) -> int:
        from aspose.words_foss.model.borders.border import Border
        return Border.get_border_number(self.line_style)

    @property
    def border_width(self) -> float:
        from aspose.words_foss.model.borders.border import Border
        return Border.get_actual_width(self.line_style, float(self.line_width_zero_aware))

    @property
    def brightness_0(self) -> int:
        return self.color.r + self.color.b + 2 * self.color.g

    @property
    def brightness_1(self) -> int:
        return self.color.b + 2 * self.color.g

    @property
    def brightness_2(self) -> int:
        return self.color.g

    def can_connect(self, rhs: Border) -> tuple[bool, bool]:
        # Invisible borders cannot connect with other borders. Single part borders do not require connections.
        if (not self.is_visible) or (self.parts_count == 1):
            return (False, False)

        is_mirrored = self.is_mirrored_with(rhs)

        result = (
            ((self.line_style == rhs.line_style) or is_mirrored)
            and (self.line_width == rhs.line_width)
            and (self.frame == rhs.frame)
        )
        return (result, is_mirrored)

    def can_continue(self, rhs: Border) -> bool:
        return self.is_visible and self.equals(rhs)

    def clone(self) -> Border:
        # Not expected to create copies of inherited borders.
        if self.is_inherited:
            raise InvalidOperationException("Cannot clone an inherited attribute.")
        return copy.copy(self)

    @overload
    @staticmethod
    def create_nil_border() -> Border: ...
    @overload
    @staticmethod
    def create_nil_border(border: Border, /) -> Border: ...
    @staticmethod
    def create_nil_border(border: Border = ..., /) -> Border:
        from aspose.words_foss.model.borders.border import Border
        if border is ...:
            border = Border()
            border._Border__is_nil = True
            return border
        border.clear_formatting()
        border._Border__is_nil = True
        return border

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    @property
    def distance_from_text(self) -> float:
        if self.is_inherited:
            return self.inherited.distance_from_text
        return float(self._Border__raw_distance_from_text)

    @distance_from_text.setter
    def distance_from_text(self, value: float) -> None:
        self.set_distance_from_text_core(value, True)

    @overload
    def equals(self, rhs: Border, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: Border | object, /) -> bool:
        from aspose.words_foss.model.borders.border import Border
        if rhs is None:
            return False
        if rhs is self:
            return True
        if type(rhs) is not Border:
            return False
        return (
            (self.line_style == rhs.line_style)
            and (self.line_width == rhs.line_width)
            and (self.color_internal.equals(rhs.color_internal))
            and (self.distance_from_text == rhs.distance_from_text)
            and (self.frame == rhs.frame)
            and (self.shadow == rhs.shadow)
            and (self.theme_color_internal == rhs.theme_color_internal)
            and (self.theme_shade == rhs.theme_shade)
            and (self.theme_tint == rhs.theme_tint)
            and (self.is_nil == rhs.is_nil)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @staticmethod
    def get_actual_width(lineStyle: LineStyle, lineWidth: float) -> float:
        from aspose.words_foss.model.borders.border import Border
        if lineStyle == LineStyle.None_:
            return 0.0
        if lineStyle in (
            LineStyle.Single,
            LineStyle.Dot,
            LineStyle.DotDash,
            LineStyle.DotDotDash,
            LineStyle.DashLargeGap,
            LineStyle.DashSmallGap,
        ):
            return lineWidth
        if lineStyle in (
            LineStyle.Double,
            LineStyle.Triple,
            LineStyle.ThinThickSmallGap,
            LineStyle.ThickThinSmallGap,
            LineStyle.ThinThickThinSmallGap,
            LineStyle.ThinThickMediumGap,
            LineStyle.ThickThinMediumGap,
            LineStyle.ThinThickThinMediumGap,
            LineStyle.ThinThickLargeGap,
            LineStyle.ThickThinLargeGap,
            LineStyle.ThinThickThinLargeGap,
            LineStyle.Emboss3D,
            LineStyle.Engrave3D,
        ):
            part_widths = Border.get_part_widths(lineStyle, lineWidth)
            total_width = 0.0
            for part_width in part_widths:
                total_width += part_width
            return total_width
        if lineStyle in (LineStyle.Thick, LineStyle.Hairline):
            return 0.75
        if lineStyle == LineStyle.Wave:
            return Border.get_wave_width(lineWidth)
        if lineStyle == LineStyle.DoubleWave:
            return Border.get_double_wave_width(lineWidth)
        # DashDotStroker, Outset and the default: the line width itself.
        return lineWidth

    @staticmethod
    def get_border_number(lineStyle: LineStyle) -> int:
        numbers = {
            LineStyle.None_: 0,
            LineStyle.Single: 1,
            LineStyle.Thick: 2,
            LineStyle.Double: 3,
            LineStyle.Dot: 4,
            LineStyle.DashLargeGap: 5,
            LineStyle.DotDash: 8,
            LineStyle.DotDotDash: 9,
            LineStyle.Triple: 10,
            LineStyle.ThinThickSmallGap: 11,
            LineStyle.ThickThinSmallGap: 12,
            LineStyle.ThinThickThinSmallGap: 13,
            LineStyle.ThinThickMediumGap: 14,
            LineStyle.ThickThinMediumGap: 15,
            LineStyle.ThinThickThinMediumGap: 16,
            LineStyle.ThinThickLargeGap: 17,
            LineStyle.ThickThinLargeGap: 18,
            LineStyle.ThinThickThinLargeGap: 19,
            LineStyle.Wave: 20,
            LineStyle.DoubleWave: 21,
            LineStyle.DashSmallGap: 22,
            LineStyle.DashDotStroker: 23,
            LineStyle.Emboss3D: 24,
            LineStyle.Engrave3D: 25,
            LineStyle.Outset: 26,
            LineStyle.Inset: 27,
            LineStyle.Hairline: 1,
        }
        return numbers.get(lineStyle, 0)

    @staticmethod
    def get_dash_pattern(lineStyle: LineStyle, lineWidth: float) -> list[float]:
        from aspose.words_foss.model.borders.border import Border
        const_dash_lengths = Border._Border__dash_pattern_map[int(lineStyle)]
        if const_dash_lengths is None:
            return None
        # Clone so we don't modify the original.
        dash_lengths = list(const_dash_lengths)
        for i in range(len(dash_lengths)):
            dash_lengths[i] *= lineWidth
        return dash_lengths

    @staticmethod
    def get_double_wave_width(lineWidth: float) -> float:
        return 6.75 * lineWidth

    def get_hash_code(self) -> int:
        result = int(self._Border__line_style)
        result = _combine_hash(result, self._Border__raw_line_width)
        color_hash = self._Border__color.get_hash_code() if self._Border__color is not None else 0
        result = _combine_hash(result, color_hash)
        result = _combine_hash(result, self._Border__raw_distance_from_text)
        result = _combine_hash(result, int(self._Border__shadow))
        result = _combine_hash(result, int(self._Border__frame))
        theme_color_hash = hash(self._Border__theme_color) if self._Border__theme_color is not None else 0
        result = _combine_hash(result, theme_color_hash)
        theme_shade_hash = hash(self._Border__theme_shade) if self._Border__theme_shade is not None else 0
        result = _combine_hash(result, theme_shade_hash)
        theme_tint_hash = hash(self._Border__theme_tint) if self._Border__theme_tint is not None else 0
        result = _combine_hash(result, theme_tint_hash)
        result = _combine_hash(result, 1 if self.is_nil else 0)
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def get_is_mirrored(lineStyle1: LineStyle, lineStyle2: LineStyle) -> bool:
        from aspose.words_foss.model.borders.border import Border
        mirrored_line_style = Border.get_mirrored_line_style(lineStyle1)
        if (mirrored_line_style != LineStyle.None_) and (mirrored_line_style == lineStyle2):
            return True

        mirrored_line_style = Border.get_mirrored_line_style(lineStyle2)
        if (mirrored_line_style != LineStyle.None_) and (mirrored_line_style == lineStyle1):
            return True

        return False

    @staticmethod
    def get_is_visible(lineStyle: LineStyle, lineWidth: float, distance: float) -> bool:
        return ((lineStyle != LineStyle.None_) and (lineWidth > 0)) or distance > 0

    @staticmethod
    def get_mirrored_line_style(lineStyle: LineStyle) -> LineStyle:
        if lineStyle == LineStyle.ThinThickSmallGap:
            return LineStyle.ThickThinSmallGap
        if lineStyle == LineStyle.ThinThickMediumGap:
            return LineStyle.ThickThinMediumGap
        if lineStyle == LineStyle.ThinThickLargeGap:
            return LineStyle.ThickThinLargeGap
        return LineStyle.None_

    @staticmethod
    def get_part_widths(lineStyle: LineStyle, lineWidth: float) -> list[float]:
        from aspose.words_foss.model.borders.border import Border
        const_part_widths = Border._Border__part_width_map[int(lineStyle)]

        # Single part border.
        if const_part_widths is None:
            return [lineWidth]

        # Clone so we don't modify the original.
        part_widths = list(const_part_widths)
        for i in range(len(part_widths)):
            if part_widths[i] >= 0:
                part_widths[i] *= lineWidth
            else:
                part_widths[i] = abs(part_widths[i])

        return part_widths

    @staticmethod
    def get_parts_count(lineStyle: LineStyle) -> int:
        from aspose.words_foss.model.borders.border import Border
        part_widths = Border._Border__part_width_map[int(lineStyle)]
        return 1 if part_widths is None else len(part_widths)

    @staticmethod
    def get_wave_width(lineWidth: float) -> float:
        return 3.0 if lineWidth < 1 else 3.75

    @staticmethod
    def get_winning_border(a: Border, b: Border) -> Border:
        if a is None:
            return b

        if b is None:
            return a

        if a.weight != b.weight:
            return a if a.weight > b.weight else b

        a_border_number = a.border_number
        b_border_number = b.border_number
        if a_border_number != b_border_number:
            return a if a_border_number > b_border_number else b

        # Styles are identical. Consider brightness. Lesser brightness wins.
        a_brightness = a.brightness_0
        b_brightness = b.brightness_0
        if a_brightness != b_brightness:
            return a if a_brightness < b_brightness else b

        a_brightness = a.brightness_1
        b_brightness = b.brightness_1
        if a_brightness != b_brightness:
            return a if a_brightness < b_brightness else b

        # For identical brightness, first border wins.
        return a if a.brightness_2 <= b.brightness_2 else b

    def has_valid_line_style(self) -> bool:
        return LineStyle.None_ <= self.line_style <= LineStyle.Inset

    @property
    def is_inherited_complex_attr(self) -> bool:
        return self.is_inherited

    def is_mirrored_with(self, rhs: Border) -> bool:
        from aspose.words_foss.model.borders.border import Border
        return Border.get_is_mirrored(self.line_style, rhs.line_style)

    @property
    def is_nil(self) -> bool:
        return self._Border__is_nil

    @is_nil.setter
    def is_nil(self, value: bool) -> None:
        self._Border__is_nil = value

    @property
    def is_visible(self) -> bool:
        return self.line_style != LineStyle.None_

    @property
    def line_width_zero_aware(self) -> float:
        original_line_width = self.line_width
        if (original_line_width != 0) or (not self.is_visible):
            return original_line_width

        line_width_output_by_default = 0.25
        return line_width_output_by_default

    @property
    def parts_count(self) -> int:
        from aspose.words_foss.model.borders.border import Border
        return Border.get_parts_count(self.line_style)

    def set_distance_from_text_core(self, distanceFromText: float, isThrow: bool) -> None:
        from aspose.words_foss.model.borders.border import Border
        if distanceFromText < 0:
            if isThrow:
                raise ArgumentOutOfRangeException("distanceFromText")
            else:
                distanceFromText = 0.0
        elif distanceFromText > Border.MaxDistanceFromText:
            if isThrow:
                raise ArgumentOutOfRangeException("distanceFromText")
            else:
                distanceFromText = Border.MaxDistanceFromText

        self.before_change()
        self._Border__raw_distance_from_text = _double_to_int32(distanceFromText)

    def set_distance_from_text_safe(self, distanceFromText: float) -> None:
        self.set_distance_from_text_core(distanceFromText, False)

    @property
    def tint_and_shade(self) -> float:
        # Note, Word stores inverted values (1 - tint) and (1 + shade) in the document.
        if stringutil.has_chars(self._Border__theme_tint):
            return 1.0 - (formatterpal.parse_hex(self._Border__theme_tint) / 255)
        if stringutil.has_chars(self._Border__theme_shade):
            return -1.0 - (formatterpal.parse_hex(self._Border__theme_shade) / -255)
        return 0.0

    @tint_and_shade.setter
    def tint_and_shade(self, value: float) -> None:
        # Word does not apply the tint or shade to non-theme colors.
        if not stringutil.has_chars(self.theme_color_internal):
            raise InvalidOperationException("TintAndShade cannot be applied to a non-theme color.")

        argumentutil.check_range_inclusive(value, -1.0, 1.0, "TintAndShade")

        self._Border__theme_tint = None
        self._Border__theme_shade = None
        # Note, Word stores inverted value (1 - tint) in the document.
        if value > 0:
            self._Border__theme_tint = formatterpal.int_to_str_x_2(_double_to_int32((1 - value) * 255))
        # Note, Word stores inverted value (1 + shade) in the document.
        if value < 0:
            self._Border__theme_shade = formatterpal.int_to_str_x_2(_double_to_int32((-1 - value) * -255))

    @property
    def total_width_and_distance(self) -> float:
        if self.is_visible:
            result = self.border_width

            if self.shadow:
                result *= 2

            result += float(self.distance_from_text)

            return result

        return 0.0

    @property
    def weight(self) -> int:
        # The borders with dotted and dashed styles shall be assigned the weight 1 regardless of the border width and number.
        if (self.line_style != LineStyle.Dot) and (self.line_style != LineStyle.DashLargeGap):
            return self.border_number * self.raw_line_width
        return 1


from inspect import getattr_static as _static

Border_partial_part_1.equals = _api.keywords(_static(Border_partial_part_1, 'equals'), False, [['rhs'], ['obj']])
