from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from aspose.words_foss.model.drawing.core.dml.fills.dmllineargradient import DmlLinearGradient
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import listutil
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathgradient import DmlPathGradient
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode import DmlTileFlipMode
    from aspose.words_foss.model.drawing.core.dml.dmlutilcore import dml_to_gradient_stops
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.dml.fills.idmlgradient import IDmlGradient
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    listutil = _lazy_import(globals(), 'listutil', 'aspose.foundation.base', 'listutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlPathGradient = _lazy_import(globals(), 'DmlPathGradient', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathgradient', 'DmlPathGradient')
    DmlPercentageOffsetRectangle = _lazy_import(globals(), 'DmlPercentageOffsetRectangle', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle', 'DmlPercentageOffsetRectangle')
    DmlTileFlipMode = _lazy_import(globals(), 'DmlTileFlipMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode', 'DmlTileFlipMode')
    dml_to_gradient_stops = _lazy_import(globals(), 'dml_to_gradient_stops', 'aspose.words_foss.model.drawing.core.dml.dmlutilcore', 'dml_to_gradient_stops')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection


class DmlGradientFill(DmlFill):
    __value_out_of_range: str = "The specified value is out of range."

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, color1: DmlColor, color2: DmlColor, style: GradientStyle, variant: GradientVariant, themeProvider: IThemeProvider, /) -> None: ...
    def __init__(self, color1: DmlColor = ..., color2: DmlColor = ..., style: GradientStyle = ..., variant: GradientVariant = ..., themeProvider: IThemeProvider = ..., /) -> None:
        self.__gradient: IDmlGradient = None
        self.__gradient_stops: list[DmlGradientStop] = None
        self.__rotate_with_shape: bool = False
        self.__tile_flip_mode: DmlTileFlipMode = DmlTileFlipMode(0)
        self.__tile_rectangle: DmlPercentageOffsetRectangle = None
        self.__gradient_stops_sorted_by_position: list[DmlGradientStop] = None
        self.__gradient_stop_collection: "GradientStopCollection" = None
        super().__init__()
        if style is ...:
            return
        if style in (GradientStyle.Horizontal, GradientStyle.Vertical, GradientStyle.DiagonalDown, GradientStyle.DiagonalUp):
            self.gradient = DmlLinearGradient(style, variant, themeProvider)
            self.gradient_stops = DmlLinearGradient.create_gradient_stops(color1, color2, variant)
        elif style == GradientStyle.FromCorner:
            self.gradient = DmlPathGradient(style, variant, themeProvider)
            self.gradient_stops = DmlPathGradient.create_from_corner_gradient_stops(color1, color2)
            self.tile_rectangle = DmlPathGradient.create_from_corner_tile_rect(variant)
        elif style == GradientStyle.FromCenter:
            self.gradient = DmlPathGradient(style, variant, themeProvider)
            self.gradient_stops = DmlPathGradient.create_from_center_gradient_stops(color1, color2, variant)
        else:
            raise ArgumentOutOfRangeException("style", style, self.__value_out_of_range)

    @property
    def angle(self) -> float:
        gradient = self.gradient
        linear_gradient = gradient if isinstance(gradient, DmlLinearGradient) else None
        return linear_gradient.angle.value_in_degrees if linear_gradient is not None else 0.0

    @angle.setter
    def angle(self, value: float) -> None:
        gradient = self.gradient
        linear_gradient = gradient if isinstance(gradient, DmlLinearGradient) else None
        if linear_gradient is not None:
            linear_gradient.angle = DmlAngle.from_degrees(value)

    def apply_style_color(self, styleColor: DmlColor) -> None:
        for gradient_stop in self.gradient_stops:
            gradient_stop.color.apply_style_color(styleColor)

    def clone(self) -> DmlFill:
        fill = DmlGradientFill()
        fill.rotate_with_shape = self.rotate_with_shape
        fill.tile_flip_mode = self.tile_flip_mode
        for gradient_stop in self.gradient_stops:
            fill.gradient_stops.append(gradient_stop.clone())
        fill.gradient = self.gradient.clone()
        fill.tile_rectangle = self.tile_rectangle.clone()
        return fill

    @property
    def dml_color_2_internal(self) -> DmlColor:
        last = self.last_gradient_stop
        return None if last is None else last.color

    @dml_color_2_internal.setter
    def dml_color_2_internal(self, value: DmlColor) -> None:
        last = self.last_gradient_stop
        if last is not None:
            last.color = value

    @property
    def dml_color_internal(self) -> DmlColor:
        first = self.first_gradient_stop
        return None if first is None else first.color

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        first = self.first_gradient_stop
        if first is not None:
            first.color = value

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.GradientFill

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return ((value.rotate_with_shape == self.rotate_with_shape) and
                (value.tile_flip_mode == self.tile_flip_mode) and
                (value.tile_rectangle == self.tile_rectangle) and
                (value.gradient == self.gradient) and
                listutil.check_are_equals(value.gradient_stops, self.gradient_stops))

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill_type(self) -> FillTypeCore:
        gradient = self.gradient
        if isinstance(gradient, DmlPathGradient):
            return gradient.get_path_fill_type()
        if isinstance(gradient, DmlLinearGradient):
            return FillTypeCore.ShadeScale if gradient.is_scaled else FillTypeCore.ShadeUnscale
        return FillTypeCore.Shade

    @property
    def first_gradient_stop(self) -> DmlGradientStop:
        if len(self.gradient_stops) == 0:
            return None
        return self.gradient_stops[0]

    @property
    def first_gradient_stop_sorted_by_position(self) -> DmlGradientStop:
        stops = self.gradient_stops_sorted_by_position
        if len(stops) == 0:
            return None
        return stops[0]

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= self.tile_rectangle.get_hash_code()
        result ^= int(self.tile_flip_mode)
        result ^= int(self.rotate_with_shape)
        result ^= hash(self.gradient)
        for stop in self.gradient_stops:
            result ^= stop.get_hash_code()
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def gradient(self) -> IDmlGradient:
        if self.__gradient is None:
            self.__gradient = DmlLinearGradient()
        return self.__gradient

    @gradient.setter
    def gradient(self, value: IDmlGradient) -> None:
        self.__gradient = value

    @property
    def gradient_colors(self) -> list[GradientColor]:
        return dml_to_gradient_stops(self.gradient_stops_sorted_by_position, self.theme_provider)

    @property
    def gradient_stop_collection(self) -> "GradientStopCollection":
        if self.__gradient_stop_collection is None:
            from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection
            self.__gradient_stop_collection = GradientStopCollection(self, self.theme_provider)
        return self.__gradient_stop_collection

    @property
    def gradient_stops(self) -> list[DmlGradientStop]:
        if self.__gradient_stops is None:
            self.__gradient_stops = []
        return self.__gradient_stops

    @gradient_stops.setter
    def gradient_stops(self, value: list[DmlGradientStop]) -> None:
        self.__gradient_stops = value

    @property
    def gradient_stops_sorted_by_position(self) -> list[DmlGradientStop]:
        if self.__gradient_stops_sorted_by_position is None:
            self.__gradient_stops_sorted_by_position = list(self.gradient_stops)
            self.__gradient_stops_sorted_by_position.sort(key=lambda stop: stop.position)
        return self.__gradient_stops_sorted_by_position

    @property
    def gradient_style(self) -> GradientStyle:
        if self.__gradient is None:
            return GradientStyle.None_
        return self.__gradient.gradient_style

    @property
    def gradient_variant(self) -> GradientVariant:
        if self.__gradient is None or self.__gradient_stops is None:
            return GradientVariant.None_
        return self.__gradient.get_gradient_variant(self.__gradient_stops)

    @property
    def is_first_gradient_stop_shifted(self) -> bool:
        first = self.first_gradient_stop_sorted_by_position
        return first is not None and not mathutil.is_zero(first.position)

    @property
    def is_last_gradient_stop_shifted(self) -> bool:
        last = self.last_gradient_stop_sorted_by_position
        return last is not None and not mathutil.are_equal(last.position, 1.0)

    @property
    def last_gradient_stop(self) -> DmlGradientStop:
        stops = self.gradient_stops
        if len(stops) == 0:
            return None
        return stops[len(stops) - 1]

    @property
    def last_gradient_stop_sorted_by_position(self) -> DmlGradientStop:
        stops = self.gradient_stops_sorted_by_position
        if len(stops) == 0:
            return None
        return stops[len(stops) - 1]

    @property
    def opacity(self) -> float:
        # When colors in gradient stops have different transparencies, the first stop's
        # transparency is returned.
        return super().opacity

    @opacity.setter
    def opacity(self, value: float) -> None:
        # Setting transparency updates colors in all gradient stops.
        for gradient_stop in self.gradient_stops:
            if gradient_stop.color is not None:
                gradient_stop.color.update_alpha(value)

    def resolve_theme_colors(self, themeProvider: IThemeProvider) -> None:
        if self.__gradient_stops is not None:
            for gradient_stop in self.__gradient_stops:
                if gradient_stop.color.color_type == DmlColorType.SchemeColor:
                    gradient_stop.color = gradient_stop.color.resolve(themeProvider)

    @property
    def rotate_with_shape(self) -> bool:
        return self.__rotate_with_shape

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        self.__rotate_with_shape = value

    @property
    def tile_flip_mode(self) -> DmlTileFlipMode:
        return self.__tile_flip_mode

    @tile_flip_mode.setter
    def tile_flip_mode(self, value: DmlTileFlipMode) -> None:
        self.__tile_flip_mode = value

    @property
    def tile_rectangle(self) -> DmlPercentageOffsetRectangle:
        if self.__tile_rectangle is None:
            self.__tile_rectangle = DmlPercentageOffsetRectangle()
        return self.__tile_rectangle

    @tile_rectangle.setter
    def tile_rectangle(self, value: DmlPercentageOffsetRectangle) -> None:
        self.__tile_rectangle = value