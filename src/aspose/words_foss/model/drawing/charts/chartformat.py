from __future__ import annotations
from aspose.words_foss.model.drawing.charts.chartformat_partial_part_1 import ChartFormat_partial_part_1
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.ifillable import IFillable
from aspose.words_foss.model.drawing.core.istrokable import IStrokable
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import hashutil
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.drawing.fill import Fill
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core import fillutil
    from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
    from aspose.words_foss.model.drawing.core.ifill import IFill
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.stroke import Stroke
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment
    from aspose.words_foss.model.themes.theme import Theme
else:
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    Fill = _lazy_import(globals(), 'Fill', 'aspose.words_foss.model.drawing.fill', 'Fill')
    fillutil = _lazy_import(globals(), 'fillutil', 'aspose.words_foss.model.drawing.core', 'fillutil')
    Stroke = _lazy_import(globals(), 'Stroke', 'aspose.words_foss.model.drawing.stroke', 'Stroke')
    TextureAlignment = _lazy_import(globals(), 'TextureAlignment', 'aspose.words_foss.model.drawing.texturealignment', 'TextureAlignment')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')


class ChartFormat(ChartFormat_partial_part_1, IFillable, IStrokable):
    __default_weight: float = 0.75
    __error_not_implemented: str = "Method or property is not implemented for ChartFormat."
    __invalid_action: str = "Object doesn't support this action."
    __not_supported_fill: str = "Fill is not supported by this chart element."

    def __init__(self, parent: IChartFormatSource) -> None:
        self.__parent: IChartFormatSource = parent
        self.__fill: Fill = None
        self.__line: Stroke = None

    def ensure_fill_can_be_updated(self) -> None:
        if not self.__parent.is_fill_supported:
            raise InvalidOperationException(self.__not_supported_fill)

        self.__parent.materialize_sp_pr()

    @property
    def fill(self) -> Fill:
        if self.__fill is None:
            self.__fill = Fill(self)

        return self.__fill

    @property
    def fill_core(self) -> DmlFill:
        fill_core = self.__parent.fill
        fill_core.parent = self
        return fill_core

    @fill_core.setter
    def fill_core(self, value: DmlFill) -> None:
        self.__parent.fill = value
        if value is not None:
            value.parent = self

    @property
    def fill_type(self) -> FillTypeCore:
        return self.fill_core.fill_type

    @property
    def fillable_back_theme_color(self) -> ThemeColor:
        return ThemeColor.None_

    @fillable_back_theme_color.setter
    def fillable_back_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def fillable_back_tint_and_shade(self) -> float:
        return 0.0

    @fillable_back_tint_and_shade.setter
    def fillable_back_tint_and_shade(self, value: float) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def fillable_base_fore_color(self) -> Color:
        return self.fill_core.color_internal_unmodified.to_color_fix_alpha().to_native_color()

    @property
    def fillable_fore_theme_color(self) -> ThemeColor:
        return ThemeColor.None_

    @fillable_fore_theme_color.setter
    def fillable_fore_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def fillable_fore_tint_and_shade(self) -> float:
        return 0.0

    @fillable_fore_tint_and_shade.setter
    def fillable_fore_tint_and_shade(self, value: float) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def fillable_theme_provider(self) -> IThemeProvider:
        theme_provider = self.__parent.theme_provider
        return theme_provider if theme_provider is not None else Theme.built_in_theme()

    @property
    def fillable_visible(self) -> bool:
        return self.fill_core.on

    @fillable_visible.setter
    def fillable_visible(self, value: bool) -> None:
        self.ensure_fill_can_be_updated()
        self.fill_core.on = value

    def get_preset_texture(self) -> PresetTexture:
        texture_hash = hashutil.get_sha_512_hash(self.fill_core.image_bytes).get_hash_code()
        return fillutil.get_texture_by_hash(texture_hash)

    def get_transparency(self, color: DmlColor) -> float:
        if color.alpha is None:
            return 0.0

        return 1 - color.alpha.value

    @property
    def gradient_angle(self) -> float:
        return self.fill_core.angle

    @gradient_angle.setter
    def gradient_angle(self, value: float) -> None:
        self.fill_core.angle = value

    @property
    def gradient_stops(self) -> "GradientStopCollection":
        gradient_fill = self.fill_core
        if not isinstance(gradient_fill, DmlGradientFill):
            raise InvalidOperationException(self.__invalid_action)

        # Materialize SpPr here so that changing gradient stops will not affect
        # the format of the parent object.
        self.__parent.materialize_sp_pr()

        return gradient_fill.gradient_stop_collection

    @property
    def is_defined(self) -> bool:
        return self.__parent.is_format_defined

    @property
    def old_on(self) -> bool:
        return self.fillable_visible

    @old_on.setter
    def old_on(self, value: bool) -> None:
        self.fillable_visible = value

    def preset_textured(self, presetTexture: PresetTexture) -> None:
        texture_name = fillutil.get_texture_name(presetTexture)
        if texture_name == "":
            raise ArgumentOutOfRangeException("The specified texture is out of range.")

        self.ensure_fill_can_be_updated()

        blip_fill = DmlBlipFill()
        blip_fill.blip_fill_mode = DmlBlipFillTile()
        blip_fill.blip.embed_image = fillutil.get_texture_bytes(texture_name)

        self.fill_core = blip_fill

    def set_default_fill(self) -> None:
        if not self.is_defined:
            return

        self.ensure_fill_can_be_updated()

        # Setting to None resets the fill; the parent then returns the default fill.
        self.__parent.fill = None

    def set_fill(self, fill: IFill) -> None:

        dml_fill = fill if isinstance(fill, DmlFill) else None
        if dml_fill is None:
            raise InvalidOperationException("Invalid fill type for this object.")

        self.fill_core = dml_fill

    def set_image(self, imageBytes: list[int]) -> None:
        self.ensure_fill_can_be_updated()

        self.fill_core = DmlBlipFill()
        self.fill_core.set_image_bytes(imageBytes)

    def set_transparency(self, color: DmlColor, value: float) -> None:
        color.update_alpha(1 - value)

    @property
    def shape_type(self) -> ChartShapeType:
        return self.__parent.shape_type

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        self.__parent.shape_type = value

    @property
    def stroke(self) -> Stroke:
        if self.__line is None:
            self.__line = Stroke(self)

        return self.__line

    @property
    def stroke_back_theme_color(self) -> ThemeColor:
        return ThemeColor.None_

    @stroke_back_theme_color.setter
    def stroke_back_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def stroke_back_tint_and_shade(self) -> float:
        return 0.0

    @stroke_back_tint_and_shade.setter
    def stroke_back_tint_and_shade(self, value: float) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def stroke_fore_theme_color(self) -> ThemeColor:
        return ThemeColor.None_

    @stroke_fore_theme_color.setter
    def stroke_fore_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def stroke_fore_tint_and_shade(self) -> float:
        return 0.0

    @stroke_fore_tint_and_shade.setter
    def stroke_fore_tint_and_shade(self, value: float) -> None:
        raise NotImplementedException(self.__error_not_implemented)

    @property
    def stroke_theme_provider(self) -> IThemeProvider:
        return self.__parent.theme_provider

    @property
    def texture_alignment(self) -> TextureAlignment:
        blip_fill = self.fill_core
        if not isinstance(blip_fill, DmlBlipFill):
            return TextureAlignment.None_

        blip_fill_tile = blip_fill.blip_fill_mode
        if not isinstance(blip_fill_tile, DmlBlipFillTile):
            return TextureAlignment.None_

        return fillutil.dml_rectangle_to_texture_alignment(blip_fill_tile.alignment)

    @texture_alignment.setter
    def texture_alignment(self, value: TextureAlignment) -> None:
        if value == TextureAlignment.None_:
            raise InvalidOperationException("TextureAlignment.None cannot be applied directly.")

        blip_fill = self.fill_core
        if not isinstance(blip_fill, DmlBlipFill):
            raise InvalidOperationException("Texture alignment can be applied to a texture fill only.")

        blip_fill_tile = blip_fill.blip_fill_mode
        if not isinstance(blip_fill_tile, DmlBlipFillTile):
            raise InvalidOperationException("Texture alignment can be applied to a tile texture fill only.")

        blip_fill_tile.alignment = fillutil.texture_to_dml_rectangle_alignment(value)