from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlshade import DmlShade
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmltint import DmlTint
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.core import fillutil
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    fillutil = _lazy_import(globals(), 'fillutil', 'aspose.words_foss.model.drawing.core', 'fillutil')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    TextureAlignment = _lazy_import(globals(), 'TextureAlignment', 'aspose.words_foss.model.drawing.texturealignment', 'TextureAlignment')


class ShapeBase_partial_part_15:
    def adjust_horizontal_rule_height(self) -> None:
        if self.is_horizontal_rule and self.shape_pr.contains(shapeattr.HRHeight):
            self.set_height_safe(
                convertutilcore.twip_to_point(
                    int(self.get_direct_shape_attr_internal(shapeattr.HRHeight))))
            self.remove_shape_attr_internal(shapeattr.HRHeight)

    @property
    def fillable_back_tint_and_shade(self) -> float:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if (not self.can_be_filled(self.fill_core.color_2_internal)
                    or self.shape_pr[shapeattr.FillBackColorExt] is None
                    or self.shape_pr[shapeattr.FillBackColorExtMod] is None):
                return 0.0
            modifier = int(self.shape_pr[shapeattr.FillBackColorExtMod])
            if -256 < modifier < 256:
                return (1.0 - (modifier / 255)) if modifier >= 0 else (-1.0 - (modifier / 255))
            return 0.0
        cur_color = self.fill_core.dml_color_2_internal
        if cur_color is None:
            return 0.0
        tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
        if tint is not None:
            return 1.0 - tint.value
        shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
        if shade is not None:
            return -1.0 + shade.value
        return 0.0

    @fillable_back_tint_and_shade.setter
    def fillable_back_tint_and_shade(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, -1.0, 1.0, "BackTintAndShade")
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if not self.can_be_filled(self.fill_core.color_2_internal):
                raise InvalidOperationException("Cannot apply BackTintAndShade to this Fill.")
            base_color = self.shape_pr[shapeattr.FillBackColorExt]
            if base_color is None:
                base_color = self.fill_core.color_2_internal
            self.shape_pr[shapeattr.FillBackColorExt] = base_color
            tint_and_shade_modifier = fillutil.vml_tint_and_shade_modifier(value)
            self.shape_pr[shapeattr.FillBackColorExtMod] = (
                tint_and_shade_modifier if value > 0 else -tint_and_shade_modifier)
            if value > 0:
                self.fill_core.color_2_internal = fillutil.vml_tint(
                    base_color, tint_and_shade_modifier)
            if value < 0:
                self.fill_core.color_2_internal = fillutil.vml_shade(
                    base_color, tint_and_shade_modifier)
        else:
            cur_color = self.fill_core.dml_color_2_internal
            if cur_color is None:
                raise InvalidOperationException("Cannot apply BackTintAndShade to this Fill.")
            shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
            if shade is not None and shade in cur_color.color_modifiers:
                cur_color.color_modifiers.remove(shade)
            tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
            if tint is not None and tint in cur_color.color_modifiers:
                cur_color.color_modifiers.remove(tint)
            if value < 0:
                cur_color.color_modifiers.append(DmlShade(1 + value))
            if value > 0:
                cur_color.color_modifiers.append(DmlTint(1 - value))

    @property
    def fillable_fore_tint_and_shade(self) -> float:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if (not self.can_be_filled(self.fill_core.color_internal)
                    or self.shape_pr[shapeattr.FillColorExt] is None
                    or self.shape_pr[shapeattr.FillColorExtMod] is None):
                return 0.0
            modifier = int(self.shape_pr[shapeattr.FillColorExtMod])
            if -256 < modifier < 256:
                return (1.0 - (modifier / 255)) if modifier >= 0 else (-1.0 - (modifier / 255))
            return 0.0
        cur_color = self.fill_core.dml_color_internal
        if cur_color is None:
            return 0.0
        tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
        if tint is not None:
            return 1.0 - tint.value
        shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
        if shade is not None:
            return -1.0 + shade.value
        return 0.0

    @fillable_fore_tint_and_shade.setter
    def fillable_fore_tint_and_shade(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, -1.0, 1.0, "ForeTintAndShade")
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if not self.can_be_filled(self.fill_core.color_internal):
                raise InvalidOperationException("Cannot apply ForeTintAndShade to this Fill.")
            base_color = self.shape_pr[shapeattr.FillColorExt]
            if base_color is None:
                base_color = self.fill_core.color_internal
            self.shape_pr[shapeattr.FillColorExt] = base_color
            tint_and_shade_modifier = fillutil.vml_tint_and_shade_modifier(value)
            self.shape_pr[shapeattr.FillColorExtMod] = (
                tint_and_shade_modifier if value >= 0 else -tint_and_shade_modifier)
            if value > 0:
                self.fill_core.color_internal = fillutil.vml_tint(
                    base_color, tint_and_shade_modifier)
            if value < 0:
                self.fill_core.color_internal = fillutil.vml_shade(
                    base_color, tint_and_shade_modifier)
        else:
            cur_color = self.fill_core.dml_color_internal
            if cur_color is None:
                raise InvalidOperationException("Cannot apply ForeTintAndShade to this Fill.")
            shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
            if shade is not None and shade in cur_color.color_modifiers:
                cur_color.color_modifiers.remove(shade)
            tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
            if tint is not None and tint in cur_color.color_modifiers:
                cur_color.color_modifiers.remove(tint)
            if value < 0:
                cur_color.color_modifiers.append(DmlShade(1 + value))
            if value > 0:
                cur_color.color_modifiers.append(DmlTint(1 - value))

    def remove_shape_attr_internal(self, key: int) -> None:
        self.remove_shape_attr(key)

    @property
    def texture_alignment(self) -> TextureAlignment:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            return TextureAlignment.None_
        dml_blip_fill = self.fill_core
        if not isinstance(dml_blip_fill, DmlBlipFill):
            return TextureAlignment.None_
        dml_blip_fill_tile = dml_blip_fill.blip_fill_mode
        if not isinstance(dml_blip_fill_tile, DmlBlipFillTile):
            return TextureAlignment.None_
        return fillutil.dml_rectangle_to_texture_alignment(dml_blip_fill_tile.alignment)

    @texture_alignment.setter
    def texture_alignment(self, value: TextureAlignment) -> None:
        if value == TextureAlignment.None_:
            raise InvalidOperationException("TextureNone cannot be applied directly.")
        if self.markup_language == ShapeMarkupLanguage.Vml:
            raise InvalidOperationException("TextureAlignment cannot be applied to VML shapes.")
        dml_blip_fill = self.fill_core
        if not isinstance(dml_blip_fill, DmlBlipFill):
            raise InvalidOperationException("TextureAlignment can be applied to texture fill only.")
        dml_blip_fill_tile = dml_blip_fill.blip_fill_mode
        if not isinstance(dml_blip_fill_tile, DmlBlipFillTile):
            raise InvalidOperationException(
                "TextureAlignment can be applied to tile texture fill only.")
        dml_blip_fill_tile.alignment = fillutil.texture_to_dml_rectangle_alignment(value)