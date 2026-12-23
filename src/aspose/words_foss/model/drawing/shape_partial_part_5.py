from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlshade import DmlShade
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmltint import DmlTint
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import fillutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    fillutil = _lazy_import(globals(), 'fillutil', 'aspose.words_foss.model.drawing.core', 'fillutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class Shape_partial_part_5:
    @property
    def stroke_back_color(self) -> DrColor:
        return self.stroke_core.color_2_internal

    @stroke_back_color.setter
    def stroke_back_color(self, value: DrColor) -> None:
        self.stroke_core.color_2_internal = value

    @property
    def stroke_back_theme_color(self) -> ThemeColor:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            return fillutil.native_to_theme_color(self.stroke_core.color_2_internal, self.document_theme)

        fill = self.stroke_core.stroke_fill
        if fill is None:
            return ThemeColor.None_

        cur_dml_color = fill.dml_color_2_internal
        if cur_dml_color is None or cur_dml_color.color_type != DmlColorType.SchemeColor:
            return ThemeColor.None_
        return cur_dml_color.value

    @stroke_back_theme_color.setter
    def stroke_back_theme_color(self, value: ThemeColor) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            self.stroke_core.color_2_internal = (
                fillutil.theme_to_native_color(value, self.document_theme)
                if value != ThemeColor.None_ else self.stroke_core.color_2_internal)
        else:
            if value == ThemeColor.None_:
                # MS Word converts ThemeColor to RGB in this case.
                cur_dml_color = self.stroke_core.stroke_fill.dml_color_2_internal
                if cur_dml_color is not None and cur_dml_color.color_type == DmlColorType.SchemeColor:
                    color = cur_dml_color.resolve(self.document_theme)
                    self.stroke_core.color_2_internal = color.create_unmodified_dr_color(self.document_theme)
            else:
                self.stroke_core.color_2_internal = DrColor.Empty
                self.stroke_core.stroke_fill.dml_color_2_internal = DmlSchemeColor(value)

    @property
    def stroke_back_tint_and_shade(self) -> float:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if (self.shape_pr[shapeattr.LineBackColorExt] is None
                    or self.shape_pr[shapeattr.LineBackColorExtMod] is None):
                return 0.0

            modifier = int(self.shape_pr[shapeattr.LineBackColorExtMod])
            if -256 < modifier < 256:
                return (1.0 - (float(modifier) / 255)) if modifier >= 0 else (-1.0 - (float(modifier) / 255))

            return 0.0

        cur_color = self.stroke_core.stroke_fill.dml_color_2_internal
        if cur_color is None:
            return 0.0

        tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
        if tint is not None:
            return 1.0 - tint.value
        shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
        if shade is not None:
            return -1.0 + shade.value
        return 0.0

    @stroke_back_tint_and_shade.setter
    def stroke_back_tint_and_shade(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, -1.0, 1.0, "BackTintAndShade")

        if self.markup_language == ShapeMarkupLanguage.Vml:
            stored = self.shape_pr[shapeattr.LineBackColorExt]
            base_color = stored if stored is not None else self.stroke_core.color_2_internal
            self.shape_pr[shapeattr.LineBackColorExt] = base_color

            tint_and_shade_modifier = fillutil.vml_tint_and_shade_modifier(value)
            self.shape_pr[shapeattr.LineBackColorExtMod] = (
                tint_and_shade_modifier if value >= 0 else -tint_and_shade_modifier)

            if value > 0:
                self.stroke_core.color_2_internal = fillutil.vml_tint(base_color, tint_and_shade_modifier)
            if value < 0:
                self.stroke_core.color_2_internal = fillutil.vml_shade(base_color, tint_and_shade_modifier)
        else:
            cur_fill = self.stroke_core.stroke_fill
            cur_color = cur_fill.dml_color_2_internal

            if cur_color is not None:
                dml_color_modifier = cur_color.get_color_modifier(DmlColorModifierType.Shade)
                if dml_color_modifier is not None:
                    cur_color.color_modifiers.remove(dml_color_modifier)
                dml_color_modifier = cur_color.get_color_modifier(DmlColorModifierType.Tint)
                if dml_color_modifier is not None:
                    cur_color.color_modifiers.remove(dml_color_modifier)

                if value < 0:
                    cur_color.color_modifiers.append(DmlShade(1 + value))
                if value > 0:
                    cur_color.color_modifiers.append(DmlTint(1 - value))

    @property
    def stroke_fore_theme_color(self) -> ThemeColor:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            return fillutil.native_to_theme_color(self.stroke_core.color_internal, self.document_theme)

        fill = self.stroke_core.stroke_fill
        if fill is None:
            return ThemeColor.None_

        cur_dml_color = fill.dml_color_internal
        if cur_dml_color is None or cur_dml_color.color_type != DmlColorType.SchemeColor:
            return ThemeColor.None_
        return cur_dml_color.value

    @stroke_fore_theme_color.setter
    def stroke_fore_theme_color(self, value: ThemeColor) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            self.stroke_core.color_internal = (
                fillutil.theme_to_native_color(value, self.document_theme)
                if value != ThemeColor.None_ else self.stroke_core.color_internal)
        else:
            if value == ThemeColor.None_:
                # MS Word converts ThemeColor to RGB in this case.
                cur_dml_color = self.stroke_core.stroke_fill.dml_color_internal
                if cur_dml_color.color_type == DmlColorType.SchemeColor:
                    color = cur_dml_color.resolve(self.document_theme)
                    self.stroke_core.color_internal = color.create_unmodified_dr_color(self.document_theme)
            else:
                self.stroke_core.color_internal = DrColor.Empty
                self.stroke_core.stroke_fill.dml_color_internal = DmlSchemeColor(value)

    @property
    def stroke_fore_tint_and_shade(self) -> float:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if (self.shape_pr[shapeattr.LineColorExt] is None
                    or self.shape_pr[shapeattr.LineColorExtMod] is None):
                return 0.0

            modifier = int(self.shape_pr[shapeattr.LineColorExtMod])
            if -256 < modifier < 256:
                return (1.0 - (float(modifier) / 255)) if modifier >= 0 else (-1.0 - (float(modifier) / 255))

            return 0.0

        cur_color = self.stroke_core.stroke_fill.dml_color_internal
        if cur_color is None:
            return 0.0

        tint = cur_color.get_color_modifier(DmlColorModifierType.Tint)
        if tint is not None:
            return 1.0 - tint.value
        shade = cur_color.get_color_modifier(DmlColorModifierType.Shade)
        if shade is not None:
            return -1.0 + shade.value
        return 0.0

    @stroke_fore_tint_and_shade.setter
    def stroke_fore_tint_and_shade(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, -1.0, 1.0, "ForeTintAndShade")

        if self.markup_language == ShapeMarkupLanguage.Vml:
            stored = self.shape_pr[shapeattr.LineColorExt]
            base_color = stored if stored is not None else self.stroke_core.color_internal
            self.shape_pr[shapeattr.LineColorExt] = base_color

            tint_and_shade_modifier = fillutil.vml_tint_and_shade_modifier(value)
            self.shape_pr[shapeattr.LineColorExtMod] = (
                tint_and_shade_modifier if value >= 0 else -tint_and_shade_modifier)

            if value > 0:
                self.stroke_core.color_internal = fillutil.vml_tint(base_color, tint_and_shade_modifier)
            if value < 0:
                self.stroke_core.color_internal = fillutil.vml_shade(base_color, tint_and_shade_modifier)
        else:
            cur_fill = self.stroke_core.stroke_fill
            cur_color = cur_fill.dml_color_internal

            dml_color_modifier = cur_color.get_color_modifier(DmlColorModifierType.Shade)
            if dml_color_modifier is not None:
                cur_color.color_modifiers.remove(dml_color_modifier)
            dml_color_modifier = cur_color.get_color_modifier(DmlColorModifierType.Tint)
            if dml_color_modifier is not None:
                cur_color.color_modifiers.remove(dml_color_modifier)

            if value < 0:
                cur_color.color_modifiers.append(DmlShade(1 + value))
            if value > 0:
                cur_color.color_modifiers.append(DmlTint(1 - value))

    @property
    def stroke_visible(self) -> bool:
        return self.stroke_core.on

    @stroke_visible.setter
    def stroke_visible(self, value: bool) -> None:
        self.stroke_core.on = value