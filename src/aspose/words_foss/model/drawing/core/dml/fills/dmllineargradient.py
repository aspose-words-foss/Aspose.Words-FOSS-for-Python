from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from aspose.words_foss.model.drawing.core.dml.fills.idmlgradient import IDmlGradient
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')


class DmlLinearGradient(IDmlGradient):
    __value_out_of_range: str = "The specified value is out of range."

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, style: GradientStyle, variant: GradientVariant, themeProvider: IThemeProvider, /) -> None: ...
    def __init__(self, style: GradientStyle = ..., variant: GradientVariant = ..., themeProvider: IThemeProvider = ..., /) -> None:
        self.__angle = DmlAngle()
        self.__is_scaled = False
        self.__theme_provider = None
        if style is not ...:
            self.angle = DmlAngle.from_degrees(DmlLinearGradient.get_degrees(style, variant))
            self.__is_scaled = True
            self.__theme_provider = themeProvider

    @property
    def angle(self) -> DmlAngle:
        return self.__angle

    @angle.setter
    def angle(self, value: DmlAngle) -> None:
        self.__angle = value

    @property
    def are_colors_in_reverse_order(self) -> bool:
        return False

    def clone(self) -> IDmlGradient:
        result = DmlLinearGradient()
        result.angle = self.angle
        result.is_scaled = self.is_scaled
        return result

    @staticmethod
    def create_gradient_stops(color1: DmlColor, color2: DmlColor, variant: GradientVariant) -> list[DmlGradientStop]:
        gradient_stops: list[DmlGradientStop] = []
        # Variants 1-2 are two-colored, and 3-4 are three-colored in VBA.
        if variant == GradientVariant.Variant1 or variant == GradientVariant.Variant2:
            gradient_stops.append(DmlGradientStop(0.0, color1))
            gradient_stops.append(DmlGradientStop(1.0, color2))
        elif variant == GradientVariant.Variant3:
            gradient_stops.append(DmlGradientStop(0.0, color1))
            gradient_stops.append(DmlGradientStop(0.5, color2))
            gradient_stops.append(DmlGradientStop(1.0, color1))
        elif variant == GradientVariant.Variant4:
            gradient_stops.append(DmlGradientStop(0.5, color1))
            gradient_stops.append(DmlGradientStop(0.0, color2))
            gradient_stops.append(DmlGradientStop(1.0, color2))
        else:
            raise ArgumentOutOfRangeException("variant", variant, DmlLinearGradient.__value_out_of_range)
        return gradient_stops

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlLinearGradient = obj
        other_angle = value.angle
        this_angle = self.angle
        if other_angle is this_angle:
            same_angle = True
        elif other_angle is None or this_angle is None:
            same_angle = False
        else:
            same_angle = other_angle == this_angle
        return value.is_scaled == self.is_scaled and same_angle

    @staticmethod
    def get_degrees(style: GradientStyle, variant: GradientVariant) -> float:
        if style == GradientStyle.Vertical:
            degrees = 0.0
        elif style == GradientStyle.DiagonalUp:
            degrees = 45.0
        elif style == GradientStyle.Horizontal:
            degrees = 90.0
        elif style == GradientStyle.DiagonalDown:
            degrees = 135.0
        else:
            degrees = 0.0

        if variant == GradientVariant.Variant2 or variant == GradientVariant.Variant4:
            degrees += 180.0

        return degrees

    def get_gradient_variant(self, gradientStops: list[DmlGradientStop]) -> GradientVariant:
        degrees = self.angle.value_in_degrees
        if (mathutil.are_equal(degrees, 0.0) or mathutil.are_equal(degrees, 45.0)
                or mathutil.are_equal(degrees, 90.0) or mathutil.are_equal(degrees, 135.0)):
            variant = GradientVariant.Variant1
        elif (mathutil.are_equal(degrees, 180.0) or mathutil.are_equal(degrees, 225.0)
              or mathutil.are_equal(degrees, 270.0) or mathutil.are_equal(degrees, 315.0)):
            variant = GradientVariant.Variant2
        else:
            return GradientVariant.None_

        if gradientStops is not None:
            # If gradientStops count is greater 2, then there can be variants 3 or 4.
            if len(gradientStops) == 3:
                # If gradient stops count equals to 3, then VBA checks also corresponding colors(see CreateGradientStop()).
                stop_a = gradientStops[int(variant) - 1]
                stop_b = gradientStops[2]
                if argumentutil.both_are_not_null(stop_a, stop_b):
                    color_a = stop_a.color.create_dr_color(self.__theme_provider, None)
                    color_b = stop_b.color.create_dr_color(self.__theme_provider, None)
                    if color_a.equals(color_b):
                        # C++ workaround
                        variant = GradientVariant(int(variant) + 2)
            elif len(gradientStops) > 3:
                # If gradient stops count is more than 3, then VBA returns variant 3 or 4 only if all colors are equal.
                prev_color = gradientStops[0].color.create_dr_color(self.__theme_provider, None)
                for i in range(1, len(gradientStops) - 1):
                    cur_color = gradientStops[i].color.create_dr_color(self.__theme_provider, None)
                    if not prev_color.equals(cur_color):
                        return variant
                    prev_color = cur_color

                # C++ workaround
                variant = GradientVariant(int(variant) + 2)

        return variant

    def get_hash_code(self) -> int:
        hash_value = 0
        hash_value ^= hash(self.angle.value)
        hash_value ^= int(self.is_scaled)
        return hash_value

    @property
    def gradient_style(self) -> GradientStyle:
        degrees = self.angle.value_in_degrees
        if mathutil.are_equal(degrees, 0.0) or mathutil.are_equal(degrees, 180.0):
            return GradientStyle.Vertical

        if mathutil.are_equal(degrees, 45.0) or mathutil.are_equal(degrees, 225.0):
            return GradientStyle.DiagonalUp

        if mathutil.are_equal(degrees, 90.0) or mathutil.are_equal(degrees, 270.0):
            return GradientStyle.Horizontal

        if mathutil.are_equal(degrees, 135.0) or mathutil.are_equal(degrees, 315.0):
            return GradientStyle.DiagonalDown

        return GradientStyle.None_

    @property
    def is_scaled(self) -> bool:
        return self.__is_scaled

    @is_scaled.setter
    def is_scaled(self, value: bool) -> None:
        self.__is_scaled = value

    def write(self, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
        builder = writer.builder
        tag_name = "w14:lin" if isTextEffect else "a:lin"
        builder.start_element(tag_name)
        builder.write_attribute("w14:ang" if isTextEffect else "ang", self.angle.value)
        builder.write_attribute("w14:scaled" if isTextEffect else "scaled", self.is_scaled)
        builder.end_element(tag_name)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()