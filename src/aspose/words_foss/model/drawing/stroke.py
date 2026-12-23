from __future__ import annotations
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.drawing.core.ifillable import IFillable
from aspose.words_foss.model.drawing.stroke_partial_part_1 import Stroke_partial_part_1
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.fill import Fill
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifill import IFill
    from aspose.words_foss.model.drawing.core.istrokable import IStrokable
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    Fill = _lazy_import(globals(), 'Fill', 'aspose.words_foss.model.drawing.fill', 'Fill')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')
    TextureAlignment = _lazy_import(globals(), 'TextureAlignment', 'aspose.words_foss.model.drawing.texturealignment', 'TextureAlignment')


class Stroke(Stroke_partial_part_1, IFillable):
    __error_preset_textured: str = "Preset texture cannot be applied to Stroke."
    __error_texture_alignment: str = "TextureAlignment cannot be applied to Stroke."
    __error_patterned: str = "Pattern cannot be applied to Stroke."
    __invalid_action: str = "Object doesn't support this action."

    def __init__(self, parent: IStrokable) -> None:
        self.__parent: IStrokable = parent
        self.__fill: Fill = None

    @property
    def back_color(self) -> Color:
        return self.color_2_internal.to_native_color()

    @back_color.setter
    def back_color(self, value: Color) -> None:
        self.color_2_internal = DrColor.from_native_color(value)

    @property
    def back_theme_color(self) -> ThemeColor:
        return self.fillable_back_theme_color

    @back_theme_color.setter
    def back_theme_color(self, value: ThemeColor) -> None:
        self.fillable_back_theme_color = value

    @property
    def base_fore_color(self) -> Color:
        return self.__parent.stroke_base_fore_color.to_native_color()

    @property
    def color_2(self) -> Color:
        return self.back_color

    @color_2.setter
    def color_2(self, value: Color) -> None:
        self.back_color = value

    @property
    def color_2_internal(self) -> DrColor:
        return self.__parent.stroke_back_color

    @color_2_internal.setter
    def color_2_internal(self, value: DrColor) -> None:
        self.__parent.stroke_back_color = value

    @property
    def color_internal(self) -> DrColor:
        return self.__parent.stroke_fore_color

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.__parent.stroke_fore_color = value

    def create_solid_fill(self) -> DmlFill:
        solid_fill: DmlFill = DmlSolidFill()
        self.__parent.stroke_fill = solid_fill
        solid_fill.parent = self
        return solid_fill

    @property
    def fill(self) -> Fill:
        if self.__fill is None:
            self.__fill = Fill(self)
        return self.__fill

    @property
    def fill_type(self) -> FillTypeCore:
        fill = self.get_fill(False)
        if fill is None:
            return FillTypeCore.Solid
        return fill.fill_type

    @property
    def fillable_back_color(self) -> Color:
        if self.fillable_visible:
            return self.__parent.stroke_back_color.to_color_fix_alpha().to_native_color()
        return Color.empty

    @fillable_back_color.setter
    def fillable_back_color(self, value: Color) -> None:
        self.__parent.stroke_back_color = DrColor.from_native_color(value)

    @property
    def fillable_back_theme_color(self) -> ThemeColor:
        if self.fillable_visible:
            return self.__parent.stroke_back_theme_color
        return ThemeColor.None_

    @fillable_back_theme_color.setter
    def fillable_back_theme_color(self, value: ThemeColor) -> None:
        self.__parent.stroke_back_theme_color = value

    @property
    def fillable_base_fore_color(self) -> Color:
        if self.fillable_visible:
            return self.__parent.stroke_base_fore_color.to_color_fix_alpha().to_native_color()
        return Color.empty

    @property
    def fillable_fore_color(self) -> Color:
        if self.fillable_visible:
            return self.__parent.stroke_fore_color.to_color_fix_alpha().to_native_color()
        return Color.empty

    @fillable_fore_color.setter
    def fillable_fore_color(self, value: Color) -> None:
        self.__parent.stroke_fore_color = DrColor.from_native_color(value)

    @property
    def fillable_fore_theme_color(self) -> ThemeColor:
        if self.fillable_visible:
            return self.__parent.stroke_fore_theme_color
        return ThemeColor.None_

    @fillable_fore_theme_color.setter
    def fillable_fore_theme_color(self, value: ThemeColor) -> None:
        self.__parent.stroke_fore_theme_color = value

    @property
    def fillable_image_bytes(self) -> list[int]:
        # There can be only Solid, Gradient and NoFill fills in stroke, so there cannot be any image.
        return None

    @property
    def fillable_theme_provider(self) -> IThemeProvider:
        return self.__parent.stroke_theme_provider

    @property
    def fillable_visible(self) -> bool:
        return self.__parent.stroke_visible

    @fillable_visible.setter
    def fillable_visible(self, value: bool) -> None:
        self.__parent.stroke_visible = value

    @property
    def filled_color(self) -> Color:
        return self.fillable_fore_color

    @filled_color.setter
    def filled_color(self, value: Color) -> None:
        self.fillable_fore_color = value

    @property
    def fore_theme_color(self) -> ThemeColor:
        return self.fillable_fore_theme_color

    @fore_theme_color.setter
    def fore_theme_color(self, value: ThemeColor) -> None:
        self.fillable_fore_theme_color = value

    def get_fill(self, isAllowAutoCreate: bool) -> DmlFill:
        value = self.__parent.stroke_fill
        if value is None:
            return self.create_solid_fill() if isAllowAutoCreate else None
        value.parent = self
        return value

    def get_pattern_type(self) -> PatternType:
        raise InvalidOperationException(self.__error_patterned)

    def get_preset_texture(self) -> PresetTexture:
        raise InvalidOperationException(self.__error_preset_textured)

    def get_transparency(self, color: DmlColor) -> float:
        alpha = color.alpha
        if alpha is None:
            return 0.0
        return 1 - alpha.value

    @property
    def gradient_angle(self) -> float:
        fill = self.get_fill(False)
        if fill is None:
            return 0.0
        return fill.angle

    @gradient_angle.setter
    def gradient_angle(self, value: float) -> None:
        fill = self.get_fill(False)
        if fill is not None:
            fill.angle = value

    @property
    def gradient_stops(self) -> 'GradientStopCollection':
        fill = self.get_fill(False)
        if not isinstance(fill, DmlGradientFill):
            raise InvalidOperationException(self.__invalid_action)
        return fill.gradient_stop_collection

    @property
    def gradient_style(self) -> GradientStyle:
        fill = self.get_fill(False)
        if fill is None:
            return GradientStyle.None_
        return fill.gradient_style

    @property
    def gradient_variant(self) -> GradientVariant:
        fill = self.get_fill(False)
        if fill is None:
            return GradientVariant.None_
        return fill.gradient_variant

    @property
    def image_bytes(self) -> list[int]:
        return self.__parent.stroke_image_bytes

    @property
    def line_fill_type(self) -> LineFillType:
        return self.__parent.line_fill_type

    @line_fill_type.setter
    def line_fill_type(self, value: LineFillType) -> None:
        self.__parent.line_fill_type = value

    @property
    def old_on(self) -> bool:
        return self.fillable_visible

    @old_on.setter
    def old_on(self, value: bool) -> None:
        self.fillable_visible = value

    @property
    def on(self) -> bool:
        return self.visible

    @on.setter
    def on(self, value: bool) -> None:
        self.visible = value

    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float) -> None:
        cur_fill = self.get_fill(False)
        if cur_fill is not None and cur_fill.dml_color_internal is not None:
            color1 = cur_fill.dml_color_internal.clone()
        else:
            color1 = DmlColor.create_from_dr_color(DrColor.Black)

        color2 = color1.clone()

        # Check either we need luminance modifier.
        if not mathutil.are_equal(degree, 0.5):
            lum_mod = DmlLuminanceModulation()
            lum_off = DmlLuminanceOffset()
            if mathutil.is_less_or_equal(degree, 0.5):
                lum_mod.value = degree * 2
                lum_off.value = 0.0
            else:
                lum_mod.value = (1 - degree) * 2
                lum_off.value = 1 - lum_mod.value

            color2.color_modifiers.append(lum_mod)
            color2.color_modifiers.append(lum_off)

        gradient_fill: DmlFill = DmlGradientFill(color1, color2, style, variant, self.__parent.stroke_theme_provider)
        self.set_fill(gradient_fill)

    def patterned(self, patternType: PatternType) -> None:
        raise InvalidOperationException(self.__error_patterned)

    def preset_textured(self, presetTexture: PresetTexture) -> None:
        raise InvalidOperationException(self.__error_preset_textured)

    @property
    def rotate_with_object(self) -> bool:
        raise InvalidOperationException(DmlFill.MsgInvalidAction)

    @rotate_with_object.setter
    def rotate_with_object(self, value: bool) -> None:
        raise InvalidOperationException(DmlFill.MsgInvalidAction)

    def set_fill(self, fill: IFill) -> None:
        dml_fill = fill if isinstance(fill, DmlFill) else None
        if dml_fill is None or dml_fill.dml_fill_type not in (
            DmlFillType.SolidFill,
            DmlFillType.GradientFill,
            DmlFillType.NoFill,
        ):
            raise InvalidOperationException("Invalid fill type for this object.")

        dml_fill.parent = self
        self.__parent.stroke_fill = dml_fill

    def set_image(self, imageBytes: list[int]) -> None:
        raise InvalidOperationException("SetImage cannot be applied to a fill of the Stroke.")

    def set_transparency(self, color: DmlColor, value: float) -> None:
        color.update_alpha(1 - value)

    def solid(self) -> None:
        fill = self.get_fill(False)
        if fill is None:
            # Most probably, the fill is VmlOutline. Just set it visible.
            self.visible = True
            return

        if fill.dml_fill_type == DmlFillType.SolidFill:
            return

        self.create_solid_fill()

    @property
    def texture_alignment(self) -> TextureAlignment:
        return TextureAlignment.None_

    @texture_alignment.setter
    def texture_alignment(self, value: TextureAlignment) -> None:
        raise InvalidOperationException(self.__error_texture_alignment)

    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant) -> None:
        cur_fill = self.get_fill(False)
        if cur_fill is not None and cur_fill.dml_color_internal is not None:
            color1 = cur_fill.dml_color_internal.clone()
        else:
            color1 = DmlColor.create_from_dr_color(DrColor.Black)

        if cur_fill is not None and cur_fill.dml_color_2_internal is not None:
            color2 = cur_fill.dml_color_2_internal.clone()
        else:
            color2 = DmlColor.create_from_dr_color(DrColor.Black)

        gradient_fill: DmlFill = DmlGradientFill(color1, color2, style, variant, self.__parent.stroke_theme_provider)
        self.set_fill(gradient_fill)

    @property
    def visible(self) -> bool:
        return self.__parent.stroke_visible

    @visible.setter
    def visible(self, value: bool) -> None:
        self.__parent.stroke_visible = value

    image_bytes = _api.as_bytes(image_bytes)
    color2 = color_2
