from __future__ import annotations
import math
import struct
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
from aspose.words_foss.model.drawing.core.dml.fills.idmlgradient import IDmlGradient
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drmatrix import DrMatrix
    from aspose.foundation.skia.system.drawing.drawing2d.matrixorder import MatrixOrder
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlenum import path_shade_type_to_dml
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype import DmlPathShadeType
    from aspose.words_foss.rw.dml.writer.dmlwriterutil import write_percentage_offset_rectangle
    from dotnet.drawing import RectangleF
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrMatrix = _lazy_import(globals(), 'DrMatrix', 'aspose.foundation.drawing.drmatrix', 'DrMatrix')
    MatrixOrder = _lazy_import(globals(), 'MatrixOrder', 'aspose.foundation.skia.system.drawing.drawing2d.matrixorder', 'MatrixOrder')
    path_shade_type_to_dml = _lazy_import(globals(), 'path_shade_type_to_dml', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'path_shade_type_to_dml')
    DmlPathShadeType = _lazy_import(globals(), 'DmlPathShadeType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype', 'DmlPathShadeType')
    write_percentage_offset_rectangle = _lazy_import(globals(), 'write_percentage_offset_rectangle', 'aspose.words_foss.rw.dml.writer.dmlwriterutil', 'write_percentage_offset_rectangle')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')


def _to_single(value: float) -> float:
    """Round a double to the nearest 32-bit float, as a C# float holds it."""
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


class DmlPathGradient(IDmlGradient):
    __value_out_of_range: str = "The specified value is out of range."
    __corner_rect_1: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle(0.0, 0.0, 1.0, 1.0)
    __corner_rect_2: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle(1.0, 0.0, 0.0, 1.0)
    __corner_rect_3: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle(0.0, 1.0, 1.0, 0.0)
    __corner_rect_4: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle(1.0, 1.0, 0.0, 0.0)
    __center_rect: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle(0.5, 0.5, 0.5, 0.5)

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, style: GradientStyle, variant: GradientVariant, themeProvider: IThemeProvider, /) -> None: ...
    def __init__(self, style: GradientStyle = ..., variant: GradientVariant = ..., themeProvider: IThemeProvider = ..., /) -> None:
        self.__fill_to_rectangle: DmlPercentageOffsetRectangle = None
        self.__path: DmlPathShadeType = DmlPathShadeType(0)
        self.__theme_provider: IThemeProvider = None
        if style is Ellipsis:
            return
        self.__fill_to_rectangle = DmlPercentageOffsetRectangle(DmlPathGradient.get_fill_to_rectangle(style, variant))
        self.__path = DmlPathShadeType.Rectangle
        self.__theme_provider = themeProvider

    @property
    def are_colors_in_reverse_order(self) -> bool:
        return True

    def clone(self) -> IDmlGradient:
        result = DmlPathGradient()
        result.path = self.path
        result.fill_to_rectangle = self.fill_to_rectangle.clone()
        return result

    @staticmethod
    def create_fit_matrix(originalBoundingBox: RectangleF, newBoundingBox: RectangleF) -> DrMatrix:
        matrix = DrMatrix()
        matrix.translate(-originalBoundingBox.x, -originalBoundingBox.y, MatrixOrder.Append)

        scale_x = _to_single(newBoundingBox.width / originalBoundingBox.width) if originalBoundingBox.width > 0 else 1.0
        scale_y = _to_single(newBoundingBox.height / originalBoundingBox.height) if originalBoundingBox.height > 0 else 1.0

        matrix.scale(scale_x, scale_y, MatrixOrder.Append)

        matrix.translate(newBoundingBox.x, newBoundingBox.y, MatrixOrder.Append)
        return matrix

    @staticmethod
    def create_from_center_gradient_stops(color1: DmlColor, color2: DmlColor, variant: GradientVariant) -> list[DmlGradientStop]:
        gradient_stops: list[DmlGradientStop] = []
        if variant == GradientVariant.Variant1:
            gradient_stops.append(DmlGradientStop(0.0, color1))
            gradient_stops.append(DmlGradientStop(1.0, color2))
        elif variant == GradientVariant.Variant2:
            gradient_stops.append(DmlGradientStop(1.0, color1))
            gradient_stops.append(DmlGradientStop(0.0, color2))
        elif variant == GradientVariant.Variant3:
            gradient_stops.append(DmlGradientStop(0.0, color1))
            gradient_stops.append(DmlGradientStop(0.5, color2))
            gradient_stops.append(DmlGradientStop(1.0, color1))
        elif variant == GradientVariant.Variant4:
            gradient_stops.append(DmlGradientStop(0.5, color1))
            gradient_stops.append(DmlGradientStop(0.0, color2))
            gradient_stops.append(DmlGradientStop(1.0, color2))
        else:
            raise ArgumentOutOfRangeException("variant", variant, DmlPathGradient.__value_out_of_range)
        return gradient_stops

    @staticmethod
    def create_from_corner_gradient_stops(color1: DmlColor, color2: DmlColor) -> list[DmlGradientStop]:
        gradient_stops: list[DmlGradientStop] = []
        gradient_stops.append(DmlGradientStop(0.0, color1))
        gradient_stops.append(DmlGradientStop(1.0, color2))
        return gradient_stops

    @staticmethod
    def create_from_corner_tile_rect(variant: GradientVariant) -> DmlPercentageOffsetRectangle:
        if variant == GradientVariant.Variant1:
            return DmlPercentageOffsetRectangle(-1.0, -1.0, 0.0, 0.0)
        if variant == GradientVariant.Variant2:
            return DmlPercentageOffsetRectangle(0.0, -1.0, -1.0, 0.0)
        if variant == GradientVariant.Variant3:
            return DmlPercentageOffsetRectangle(-1.0, 0.0, 0.0, -1.0)
        if variant == GradientVariant.Variant4:
            return DmlPercentageOffsetRectangle(0.0, 0.0, -1.0, -1.0)
        raise ArgumentOutOfRangeException("variant", variant, DmlPathGradient.__value_out_of_range)

    def equals(self, obj: object) -> bool:
        if obj is self:
            return True

        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj
        if not (value.path == self.path):
            return False

        other_rect = value.fill_to_rectangle
        own_rect = self.fill_to_rectangle
        if other_rect is own_rect:
            return True
        if other_rect is None or own_rect is None:
            return False
        return other_rect.equals(own_rect)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def fill_to_rectangle(self) -> DmlPercentageOffsetRectangle:
        if self.__fill_to_rectangle is None:
            self.__fill_to_rectangle = DmlPercentageOffsetRectangle()
        return self.__fill_to_rectangle

    @fill_to_rectangle.setter
    def fill_to_rectangle(self, value: DmlPercentageOffsetRectangle) -> None:
        self.__fill_to_rectangle = value

    @staticmethod
    def get_fill_to_rectangle(style: GradientStyle, variant: GradientVariant) -> DmlPercentageOffsetRectangle:
        if style == GradientStyle.FromCorner:
            if variant == GradientVariant.Variant1:
                return DmlPathGradient.__corner_rect_1
            if variant == GradientVariant.Variant2:
                return DmlPathGradient.__corner_rect_2
            if variant == GradientVariant.Variant3:
                return DmlPathGradient.__corner_rect_3
            if variant == GradientVariant.Variant4:
                return DmlPathGradient.__corner_rect_4
            raise ArgumentOutOfRangeException("variant", variant, DmlPathGradient.__value_out_of_range)
        if style == GradientStyle.FromCenter:
            return DmlPathGradient.__center_rect
        raise ArgumentOutOfRangeException("style", style, DmlPathGradient.__value_out_of_range)

    def get_from_center_gradient_variant(self, gradientStops: list[DmlGradientStop]) -> GradientVariant:

        if gradientStops is None or len(gradientStops) < 3:
            return GradientVariant.Variant1

        if len(gradientStops) == 3:
            # If there are three gradient stops, then this can be variant 3 or 4.
            # First check if this is variant 3.
            stop_a = gradientStops[0]
            stop_b = gradientStops[2]
            if argumentutil.both_are_not_null(stop_a, stop_b):
                color_a = stop_a.color.create_dr_color(self.__theme_provider, None)
                color_b = stop_b.color.create_dr_color(self.__theme_provider, None)
                if color_a.equals(color_b):
                    return GradientVariant.Variant3

                # If we here, then this is actually can be variant 4.
                # However, Word returns 3 and we should mimic such behavior.
                stop_a = gradientStops[1]
                if stop_a is not None:
                    color_a = stop_a.color.create_dr_color(self.__theme_provider, None)
                    if color_a.equals(color_b):
                        return GradientVariant.Variant3

            # There are no equal colors, so this is variant 1.
            return GradientVariant.Variant1

        # If we here, then gradient stops count greater 3.
        # If all colors are equal, then this is variant 3, otherwise this is variant 1.
        prev_color = gradientStops[0].color.create_dr_color(self.__theme_provider, None)
        for i in range(1, len(gradientStops) - 1):
            cur_color = gradientStops[i].color.create_dr_color(self.__theme_provider, None)
            if not prev_color.equals(cur_color):
                return GradientVariant.Variant1

            prev_color = cur_color

        return GradientVariant.Variant3

    def get_from_corner_gradient_variant(self) -> GradientVariant:
        if self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_1):
            return GradientVariant.Variant1

        if self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_2):
            return GradientVariant.Variant2

        if self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_3):
            return GradientVariant.Variant3

        if self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_4):
            return GradientVariant.Variant4

        return GradientVariant.None_

    def get_gradient_variant(self, gradientStops: list[DmlGradientStop]) -> GradientVariant:
        if self.__fill_to_rectangle is not None:
            if self.__fill_to_rectangle.equals(DmlPathGradient.__center_rect):
                return self.get_from_center_gradient_variant(gradientStops)
            return self.get_from_corner_gradient_variant()

        return GradientVariant.None_

    def get_hash_code(self) -> int:
        hash_value = 0
        hash_value ^= int(self.path)
        hash_value ^= self.fill_to_rectangle.get_hash_code()
        return hash_value

    def get_path_fill_type(self) -> FillTypeCore:
        if self.__path == DmlPathShadeType.Shape or self.__path == DmlPathShadeType.Circle:
            return FillTypeCore.ShadeShape
        if self.__path == DmlPathShadeType.Rectangle:
            return FillTypeCore.ShadeCenter
        return FillTypeCore.Shade

    @property
    def gradient_style(self) -> GradientStyle:
        if self.__fill_to_rectangle is not None:
            if self.__fill_to_rectangle.equals(DmlPathGradient.__center_rect):
                return GradientStyle.FromCenter

            if (self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_1) or
                    self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_2) or
                    self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_3) or
                    self.__fill_to_rectangle.equals(DmlPathGradient.__corner_rect_4)):
                return GradientStyle.FromCorner

        return GradientStyle.None_

    @property
    def path(self) -> DmlPathShadeType:
        return self.__path

    @path.setter
    def path(self, value: DmlPathShadeType) -> None:
        self.__path = value

    def write(self, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
        builder = writer.builder
        is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)
        tag_name = "w14:path" if isTextEffect else "a:path"
        builder.start_element(tag_name)
        builder.write_attribute("w14:path" if isTextEffect else "path", path_shade_type_to_dml(self.path))
        write_percentage_offset_rectangle(
            self.fill_to_rectangle,
            "w14" if isTextEffect else "a",
            "fillToRect",
            False,
            builder,
            is_iso_strict)
        builder.end_element(tag_name)