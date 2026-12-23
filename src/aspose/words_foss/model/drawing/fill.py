from __future__ import annotations

import typing
from typing import TYPE_CHECKING, overload

from dotnet.drawing import Color
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import File
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.filltype import FillType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifillable import IFillable
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FillType = _lazy_import(globals(), 'FillType', 'aspose.words_foss.model.drawing.filltype', 'FillType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')
    PresetTexture = _lazy_import(globals(), 'PresetTexture', 'aspose.words_foss.model.drawing.presettexture', 'PresetTexture')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection


class Fill:
    __error_patterned: str = "PatternType.None cannot be applied directly."

    def __init__(self, parent: IFillable) -> None:
        self.__parent: IFillable = parent

    @property
    def back_color(self) -> Color:
        return self.__parent.fillable_back_color

    @back_color.setter
    def back_color(self, value: Color) -> None:
        self.__parent.fillable_back_color = value

    @property
    def back_theme_color(self) -> ThemeColor:
        return self.__parent.fillable_back_theme_color

    @back_theme_color.setter
    def back_theme_color(self, value: ThemeColor) -> None:
        self.__parent.fillable_back_theme_color = value

    @property
    def back_tint_and_shade(self) -> float:
        return self.__parent.fillable_back_tint_and_shade

    @back_tint_and_shade.setter
    def back_tint_and_shade(self, value: float) -> None:
        self.__parent.fillable_back_tint_and_shade = value

    @property
    def base_fore_color(self) -> Color:
        return self.__parent.fillable_base_fore_color

    @property
    def color(self) -> Color:
        return self.__parent.filled_color

    @color.setter
    def color(self, value: Color) -> None:
        self.__parent.filled_color = value

    @property
    def fill_type(self) -> FillType:
        if not self.__parent.fillable_visible:
            return FillType.Solid
        core = self.__parent.fill_type
        if core == FillTypeCore.Solid:
            return FillType.Solid
        if core == FillTypeCore.Pattern:
            return FillType.Patterned
        if core == FillTypeCore.Texture:
            return FillType.Textured
        if core == FillTypeCore.Picture:
            return FillType.Picture
        if core in (
            FillTypeCore.Shade,
            FillTypeCore.ShadeCenter,
            FillTypeCore.ShadeShape,
            FillTypeCore.ShadeScale,
            FillTypeCore.ShadeTitle,
            FillTypeCore.ShadeUnscale,
        ):
            return FillType.Gradient
        if core == FillTypeCore.Background:
            return FillType.Background
        raise ArgumentOutOfRangeException("FillType")

    @property
    def fore_color(self) -> Color:
        return self.__parent.fillable_fore_color

    @fore_color.setter
    def fore_color(self, value: Color) -> None:
        self.__parent.fillable_fore_color = value

    @property
    def fore_theme_color(self) -> ThemeColor:
        return self.__parent.fillable_fore_theme_color

    @fore_theme_color.setter
    def fore_theme_color(self, value: ThemeColor) -> None:
        self.__parent.fillable_fore_theme_color = value

    @property
    def fore_tint_and_shade(self) -> float:
        return self.__parent.fillable_fore_tint_and_shade

    @fore_tint_and_shade.setter
    def fore_tint_and_shade(self, value: float) -> None:
        self.__parent.fillable_fore_tint_and_shade = value

    @property
    def gradient_angle(self) -> float:
        return self.__parent.gradient_angle

    @gradient_angle.setter
    def gradient_angle(self, value: float) -> None:
        self.__parent.gradient_angle = value

    @property
    def gradient_stops(self) -> "GradientStopCollection":
        return self.__parent.gradient_stops

    @property
    def gradient_style(self) -> GradientStyle:
        return self.__parent.gradient_style

    @property
    def gradient_variant(self) -> GradientVariant:
        return self.__parent.gradient_variant

    @property
    def image_bytes(self) -> list[int]:
        return self.__parent.fillable_image_bytes

    @overload
    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float, /) -> None: ...
    @overload
    def one_color_gradient(self, color: Color, style: GradientStyle, variant: GradientVariant, degree: float, /) -> None: ...
    def one_color_gradient(self, style: GradientStyle | Color, variant: GradientVariant | GradientStyle, degree: float | GradientVariant, degree_4: float = ..., /) -> None:
        if degree_4 is ...:
            self.__parent.one_color_gradient(style, variant, degree)
            return
        color = style
        gradient_style = variant
        gradient_variant = degree
        gradient_degree = degree_4
        # Generate a simple gradient so that the fillable fore color can be set.
        self.__parent.one_color_gradient(gradient_style, GradientVariant.Variant1, gradient_degree)
        self.__parent.fillable_fore_color = color
        # Generate the final gradient.
        self.__parent.one_color_gradient(gradient_style, gradient_variant, gradient_degree)

    @property
    def opacity(self) -> float:
        return self.__parent.old_opacity

    @opacity.setter
    def opacity(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Opacity")
        self.__parent.old_opacity = value

    @property
    def pattern(self) -> PatternType:
        return self.__parent.get_pattern_type()

    @overload
    def patterned(self, patternType: PatternType, /) -> None: ...
    @overload
    def patterned(self, patternType: PatternType, foreColor: Color, backColor: Color, /) -> None: ...
    def patterned(self, patternType: PatternType, foreColor: Color = ..., backColor: Color = ..., /) -> None:
        if patternType == PatternType.None_:
            raise ArgumentException(self.__error_patterned)
        self.__parent.patterned(patternType)
        if foreColor is not ...:
            self.__parent.fillable_fore_color = foreColor
            self.__parent.fillable_back_color = backColor

    @property
    def preset_texture(self) -> PresetTexture:
        return self.__parent.get_preset_texture()

    def preset_textured(self, presetTexture: PresetTexture) -> None:
        if presetTexture == PresetTexture.None_:
            raise ArgumentException("PresetTexture.None cannot be applied directly.")
        self.__parent.preset_textured(presetTexture)

    @property
    def rotate_with_object(self) -> bool:
        return self.__parent.rotate_with_object

    @rotate_with_object.setter
    def rotate_with_object(self, value: bool) -> None:
        self.__parent.rotate_with_object = value

    @overload
    def set_image(self, fileName: str, /) -> None: ...
    @overload
    def set_image(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def set_image(self, imageBytes: list[int], /) -> None: ...
    def set_image(self, fileName: str | typing.IO[bytes] | list[int], /) -> None:
        if isinstance(fileName, (bytes, bytearray, memoryview)):
            fileName = list(fileName)
        if isinstance(fileName, str):
            image_bytes = File.read_all_bytes(fileName)
        elif isinstance(fileName, list):
            image_bytes = fileName
        else:
            length = streams.length(fileName)
            count = ((length + 2**31) & 0xFFFFFFFF) - 2**31
            image_bytes = [0] * count
            streamutil.read(fileName, image_bytes, 0, count)
        self.__parent.set_image(image_bytes)

    @overload
    def solid(self) -> None: ...
    @overload
    def solid(self, color: Color, /) -> None: ...
    def solid(self, color: Color = ..., /) -> None:
        self.__parent.solid()
        if color is not ...:
            self.__parent.fillable_fore_color = color

    @property
    def texture_alignment(self) -> TextureAlignment:
        return self.__parent.texture_alignment

    @texture_alignment.setter
    def texture_alignment(self, value: TextureAlignment) -> None:
        self.__parent.texture_alignment = value

    @property
    def transparency(self) -> float:
        return self.__parent.fillable_transparency

    @transparency.setter
    def transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Transparency")
        self.__parent.fillable_transparency = value

    @overload
    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant, /) -> None: ...
    @overload
    def two_color_gradient(self, color1: Color, color2: Color, style: GradientStyle, variant: GradientVariant, /) -> None: ...
    def two_color_gradient(self, style: GradientStyle | Color, variant: GradientVariant | Color, style_3: GradientStyle = ..., variant_4: GradientVariant = ..., /) -> None:
        if style_3 is ...:
            self.__parent.two_color_gradient(style, variant)
            return
        color1 = style
        color2 = variant
        # Generate a simple gradient so that the fore and back colors can be set.
        self.__parent.two_color_gradient(style_3, GradientVariant.Variant1)
        self.__parent.fillable_fore_color = color1
        self.__parent.fillable_back_color = color2
        # Generate the final gradient.
        self.__parent.two_color_gradient(style_3, variant_4)

    @property
    def visible(self) -> bool:
        return self.__parent.fillable_visible

    @visible.setter
    def visible(self, value: bool) -> None:
        self.__parent.fillable_visible = value

    image_bytes = _api.as_bytes(image_bytes)


from inspect import getattr_static as _static

Fill.one_color_gradient = _api.keywords(_static(Fill, 'one_color_gradient'), False, [['style', 'variant', 'degree'], ['color', 'style', 'variant', 'degree']])
Fill.patterned = _api.keywords(_static(Fill, 'patterned'), False, [['patternType'], ['patternType', 'foreColor', 'backColor']])
Fill.preset_textured = _api.keywords(_static(Fill, 'preset_textured'), False, [['presetTexture']])
Fill.set_image = _api.keywords(_static(Fill, 'set_image'), False, [['fileName'], ['stream'], ['imageBytes']])
Fill.solid = _api.keywords(_static(Fill, 'solid'), False, [[], ['color']])
Fill.two_color_gradient = _api.keywords(_static(Fill, 'two_color_gradient'), False, [['style', 'variant'], ['color1', 'color2', 'style', 'variant']])
