from __future__ import annotations
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.text.iinline import IInline
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')


class Font_partial_part_4:
    """Part 4 of Font: the fill and colour members that Font inherits."""

    @property
    def auto_color(self) -> Color:
        # If color is not 'auto', then simply return it.
        if self.color != Color.empty:
            return self.color

        from aspose.words_foss.model.text import inlinehelper

        shading = inlinehelper.top_visible_shading(self._Font__parent)
        if shading is None:
            # WORDSNET-26032 Word returns color of style font reference inside Dml shape.
            inline = self._Font__parent if isinstance(self._Font__parent, IInline) else None
            if inline is not None and inline.parent_paragraph_i_inline is not None:
                from aspose.words_foss.model.drawing.shape import Shape

                parent_shape = inline.parent_paragraph_i_inline.first_non_markup_parent_node
                if isinstance(parent_shape, Shape) and parent_shape.is_dml_shape:
                    if (parent_shape.dml_shape.style is not None
                            and not parent_shape.dml_shape.style.font_reference.color.is_empty):
                        dr_color = parent_shape.dml_shape.style.font_reference.color.create_dr_color(
                            self.theme, None)
                        return dr_color.to_native_color()
            # Color.Black is a named colour, not in dotnet.drawing: its ARGB value.
            return Color.from_argb(255, 0, 0, 0)

        from aspose.words_foss.model.text.fontcolorresolver import FontColorResolver

        if FontColorResolver.resolve_auto_font_color_on_shading(shading) == DrColor.Black:
            # Color.Black, as its ARGB value.
            return Color.from_argb(255, 0, 0, 0)
        # Color.White, as its ARGB value.
        return Color.from_argb(255, 255, 255, 255)

    @property
    def color(self) -> Color:
        return self.color_internal.to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        self.color_internal = DrColor.from_native_color(value)

    @property
    def fillable_back_color(self) -> Color:
        fill = self.get_fill(False)
        if fill is None:
            return Color.empty
        return fill.color_2_internal.to_color_fix_alpha().to_native_color()

    @fillable_back_color.setter
    def fillable_back_color(self, value: Color) -> None:
        fill = self.get_fill(True)
        # Word VBA does not throw, but also does not change the color in 'none' fill.
        if fill.dml_fill_type == DmlFillType.NoFill:
            return
        # The gradient colour is set the same way as for shapes, for uniformity.
        fill.color_2_internal = DrColor.from_native_color(value)

    @property
    def fillable_base_fore_color(self) -> Color:
        fill = self.get_fill(False)
        if fill is None:
            return Color.empty
        return fill.color_internal_unmodified.to_color_fix_alpha().to_native_color()

    @property
    def fillable_fore_color(self) -> Color:
        fill = self.get_fill(False)
        if fill is None:
            return Color.empty
        return fill.color_internal.to_color_fix_alpha().to_native_color()

    @fillable_fore_color.setter
    def fillable_fore_color(self, value: Color) -> None:
        fill = self.get_fill(True)
        # Word VBA allows to set up color for NoFill and changes the type of fill to Solid implicitly.
        if fill.dml_fill_type == DmlFillType.NoFill:
            fill = self.create_solid_fill()
        fill.color_internal = DrColor.from_native_color(value)

    @property
    def fillable_transparency(self) -> float:
        fill = self.get_fill(False)
        if fill is None:
            return 0.0
        # Word VBA returns 1.0 for NoFill.
        if fill.dml_fill_type == DmlFillType.NoFill:
            return 1.0
        # DmlFill.Opacity in case of missing alpha returns the value intended for the shape,
        # so the case is checked here directly.
        if fill.dml_color_internal is None or fill.dml_color_internal.alpha is None:
            return 0.0
        return fill.opacity

    @fillable_transparency.setter
    def fillable_transparency(self, value: float) -> None:
        fill = self.get_fill(True)
        # Word VBA allows to set up opacity (transparency) for NoFill and
        # changes the type of fill to Solid implicitly.
        if fill.dml_fill_type == DmlFillType.NoFill:
            fill = self.create_solid_fill()
        fill.opacity = value

    @property
    def filled_color(self) -> Color:
        return self.fillable_fore_color

    @filled_color.setter
    def filled_color(self, value: Color) -> None:
        self.fillable_fore_color = value

    def get_transparency(self, color: DmlColor) -> float:
        if color.alpha is None:
            return 0.0
        return color.alpha.value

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
    def old_opacity(self) -> float:
        return 1 - self.fillable_transparency

    @old_opacity.setter
    def old_opacity(self, value: float) -> None:
        self.fillable_transparency = 1 - value

    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float) -> None:
        from aspose.words_foss.model.themes.theme import Theme

        theme = Theme.built_in_theme() if self.theme is None else self.theme

        cur_fill = self.get_fill(False)
        if cur_fill is not None and cur_fill.dml_color_internal is not None:
            color_1 = cur_fill.dml_color_internal.clone()
        else:
            # Word VBA sets fully opaque black color to the new Gradient fill.
            color_1 = DmlColor.create_from_dr_color(DrColor.Black)

        color_2 = color_1.clone()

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

            color_2.color_modifiers.append(lum_mod)
            color_2.color_modifiers.append(lum_off)

        gradient_fill = DmlGradientFill(color_1, color_2, style, variant, theme)
        self.set_fill(gradient_fill)

    def set_transparency(self, color: DmlColor, value: float) -> None:
        color.update_alpha(value)

    def solid(self) -> None:
        fill = self.get_fill(False)
        if fill is None or fill.dml_fill_type != DmlFillType.SolidFill:
            fill = self.create_solid_fill()
            # Word VBA sets fully opaque black color to the new Solid fill.
            fill.color_internal = DrColor.Black

    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant) -> None:
        from aspose.words_foss.model.themes.theme import Theme

        theme = Theme.built_in_theme() if self.theme is None else self.theme

        cur_fill = self.get_fill(False)
        if cur_fill is not None and cur_fill.dml_color_internal is not None:
            color_1 = cur_fill.dml_color_internal.clone()
        else:
            # Word VBA sets fully opaque black color to the new Gradient fill.
            color_1 = DmlColor.create_from_dr_color(DrColor.Black)

        if cur_fill is not None and cur_fill.dml_color_2_internal is not None:
            color_2 = cur_fill.dml_color_2_internal.clone()
        else:
            # Word VBA sets fully opaque black color to the new Gradient fill.
            color_2 = DmlColor.create_from_dr_color(DrColor.Black)

        gradient_fill = DmlGradientFill(color_1, color_2, style, variant, theme)
        self.set_fill(gradient_fill)