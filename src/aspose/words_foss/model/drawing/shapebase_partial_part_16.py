from __future__ import annotations
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core import fillutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    fillutil = _lazy_import(globals(), 'fillutil', 'aspose.words_foss.model.drawing.core', 'fillutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class ShapeBase_partial_part_16:
    @property
    def fill_type(self) -> FillTypeCore:
        return self.fill_core.fill_type

    @property
    def fillable_back_color(self) -> Color:
        return self.fill_core.color_2_internal.to_color_fix_alpha().to_native_color()

    @fillable_back_color.setter
    def fillable_back_color(self, value: Color) -> None:
        # Word VBA allows to set up color for NoFill and changes the type of the fill to Patterned implicitly.
        if isinstance(self.fill_core, DmlNoFill):
            self.set_fill(DmlPatternFill())

        self.fill_core.color_2_internal = DrColor.from_native_color(value)

    @property
    def fillable_back_theme_color(self) -> ThemeColor:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if self.can_be_filled(self.fill_core.color_2_internal):
                return fillutil.native_to_theme_color(self.fill_core.color_2_internal, self.document_theme)
            return ThemeColor.None_

        cur_fill = self.fill_core
        cur_dml_color = cur_fill.dml_color_2_internal
        if cur_dml_color is None or cur_dml_color.color_type != DmlColorType.SchemeColor:
            return ThemeColor.None_
        return cur_dml_color.value

    @fillable_back_theme_color.setter
    def fillable_back_theme_color(self, value: ThemeColor) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            # Implemented for uniformity with ShapeMarkupLanguage.Dml.
            if self.fill_core.fill_type == FillTypeCore.Picture or self.fill_core.fill_type == FillTypeCore.Texture:
                raise InvalidOperationException("Cannot set BackThemeColor to this Fill.")
            if value == ThemeColor.None_:
                self.shape_pr[shapeattr.Filled] = False
            elif self.fill_core.color_2_internal is None or not self.fill_core.on:
                # For NoFill the pattern fill is set by default with the same ForeThemeColor and BackThemeColor.
                self.fill_core.fill_type = FillTypeCore.Pattern
                self.shape_pr[shapeattr.Filled] = True
                self.fill_core.color_internal = fillutil.theme_to_native_color(value, self.document_theme)

            self.fill_core.color_2_internal = fillutil.theme_to_native_color(value, self.document_theme)
        else:
            cur_fill = self.fill_core

            if value == ThemeColor.None_:
                cur_dr_color = cur_fill.color_2_internal
                cur_fill.color_2_internal = DrColor.Empty
                cur_fill.color_2_internal = cur_dr_color
                return

            cur_theme_color = DmlSchemeColor(value)
            fill_type = cur_fill.dml_fill_type
            if fill_type == DmlFillType.GradientFill or fill_type == DmlFillType.PatternFill:
                cur_fill.dml_color_2_internal = cur_theme_color
            elif fill_type in (DmlFillType.GroupFill, DmlFillType.NoFill, DmlFillType.SolidFill, DmlFillType.StyleFill):
                # For NoFill the pattern fill is set by default with the same ForeThemeColor and BackThemeColor.
                # VBA doesn't apply BackThemeColor to Solid fill, it just does nothing. I think this behavior is wrong,
                # so I made the behavior similar to assigning BackThemeColor for NoFill.
                pattern_fill = DmlPatternFill()
                pattern_fill.foreground_color = cur_theme_color
                pattern_fill.background_color = cur_theme_color
                self.set_fill(pattern_fill)
            else:
                raise InvalidOperationException("Cannot set BackThemeColor to this Fill.")

    @property
    def fillable_base_fore_color(self) -> Color:
        return self.fill_core.color_internal_unmodified.to_color_fix_alpha().to_native_color()

    @property
    def fillable_fore_theme_color(self) -> ThemeColor:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if self.can_be_filled(self.fill_core.color_internal):
                return fillutil.native_to_theme_color(self.fill_core.color_internal, self.document_theme)
            return ThemeColor.None_

        cur_fill = self.fill_core
        cur_dml_color = cur_fill.dml_color_internal
        if cur_dml_color is None or cur_dml_color.color_type != DmlColorType.SchemeColor:
            return ThemeColor.None_
        return cur_dml_color.value

    @fillable_fore_theme_color.setter
    def fillable_fore_theme_color(self, value: ThemeColor) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            # Implemented for uniformity with ShapeMarkupLanguage.Dml.
            if self.fill_core.fill_type == FillTypeCore.Picture or self.fill_core.fill_type == FillTypeCore.Texture:
                raise InvalidOperationException("Cannot set ForeThemeColor to this Fill.")
            if value == ThemeColor.None_:
                self.shape_pr[shapeattr.Filled] = False
            elif self.fill_core.color_internal is None or not self.fill_core.on:
                self.fill_core.fill_type = FillTypeCore.Solid
                self.shape_pr[shapeattr.Filled] = True

            self.fill_core.color_internal = fillutil.theme_to_native_color(value, self.document_theme)
        else:
            cur_fill = self.fill_core
            if cur_fill.dml_fill_type == DmlFillType.BlipFill:
                raise InvalidOperationException("Cannot set ForeThemeColor to this Fill.")

            if value == ThemeColor.None_:
                cur_dr_color = cur_fill.color_internal
                cur_fill.color_internal = DrColor.Empty
                cur_fill.color_internal = cur_dr_color
            else:
                cur_fill.dml_color_internal = DmlSchemeColor(value)

    def preset_textured(self, presetTexture: PresetTexture) -> None:
        texture_name = fillutil.get_texture_name(presetTexture)
        if texture_name == "":
            raise ArgumentOutOfRangeException("The specified texture is out of range.")

        if self.markup_language == ShapeMarkupLanguage.Vml:
            self.fill_core.fill_type = FillTypeCore.Texture
            self.shape_pr[shapeattr.Filled] = True
            self.shape_pr[shapeattr.FillImageBytes] = fillutil.get_texture_bytes(texture_name)
            # Mimics MS Word behaviour.
            self.shape_pr[shapeattr.FillBlipName] = fillutil.get_texture_title(presetTexture)
            fill_color = fillutil.get_fill_color(presetTexture)
            if fill_color is not None:
                self.shape_pr[shapeattr.FillColor] = fill_color
            else:
                self.remove_shape_attr_internal(shapeattr.FillColor)
        else:
            blip_fill = DmlBlipFill()
            blip_fill.blip_fill_mode = DmlBlipFillTile()
            blip_fill.blip.embed_image = fillutil.get_texture_bytes(texture_name)

            self.set_fill(blip_fill)

    def solid(self) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            self.fill_core.fill_type = FillTypeCore.Solid
        else:
            cur_fill = self.fill_core
            if cur_fill.dml_fill_type != DmlFillType.SolidFill and cur_fill.dml_fill_type != DmlFillType.NoFill:
                # Mimic Word VBA: use either existing color if any, or a new white color otherwise.
                # Also, after color is set, Word VBA resets its transparency to a fully opaque color.
                if cur_fill.dml_color_internal is not None:
                    dml_color = cur_fill.dml_color_internal.clone().update_alpha(1.0)
                else:
                    dml_color = DmlColor.create_from_dr_color(DrColor.White)
                cur_fill = DmlSolidFill(dml_color)

                self.set_fill(cur_fill)