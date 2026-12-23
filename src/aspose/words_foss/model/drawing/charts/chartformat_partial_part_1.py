from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlshade import DmlShade
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmltint import DmlTint
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')


class ChartFormat_partial_part_1:

    @property
    def dash_style(self) -> DashStyle:
        return self.stroke_core.dash_style

    @dash_style.setter
    def dash_style(self, value: DashStyle) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.dash_style = value

    @property
    def end_arrow_length(self) -> ArrowLength:
        return self.stroke_core.end_arrow_length

    @end_arrow_length.setter
    def end_arrow_length(self, value: ArrowLength) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.end_arrow_length = value

    @property
    def end_arrow_type(self) -> ArrowType:
        return self.stroke_core.end_arrow_type

    @end_arrow_type.setter
    def end_arrow_type(self, value: ArrowType) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.end_arrow_type = value

    @property
    def end_arrow_width(self) -> ArrowWidth:
        return self.stroke_core.end_arrow_width

    @end_arrow_width.setter
    def end_arrow_width(self, value: ArrowWidth) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.end_arrow_width = value

    @property
    def end_cap(self) -> EndCap:
        return self.stroke_core.end_cap

    @end_cap.setter
    def end_cap(self, value: EndCap) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.end_cap = value

    @property
    def fillable_back_color(self) -> Color:
        return self.fill_core.color_2_internal.to_color_fix_alpha().to_native_color()

    @fillable_back_color.setter
    def fillable_back_color(self, value: Color) -> None:
        self.ensure_fill_can_be_updated()
        if self.fill_core.dml_fill_type != DmlFillType.NoFill:
            self.fill_core.color_2_internal = DrColor.from_native_color(value)

    @property
    def fillable_fore_color(self) -> Color:
        # Transparency/Opacity properties are stored as color alpha: return color with 0xff alpha here.
        return self.fill_core.color_internal.to_color_fix_alpha().to_native_color()

    @fillable_fore_color.setter
    def fillable_fore_color(self, value: Color) -> None:
        self.ensure_fill_can_be_updated()
        if self.fill_core.dml_fill_type == DmlFillType.NoFill:
            self.fill_core = DmlSolidFill()
        self.fill_core.color_internal = DrColor.from_native_color(value)

    @property
    def fillable_image_bytes(self) -> list[int]:
        return (self.fill_core.blip.embed_image
                if self.fill_core.dml_fill_type == DmlFillType.BlipFill
                else None)

    @property
    def fillable_transparency(self) -> float:
        return 1 - self.fill_core.opacity

    @fillable_transparency.setter
    def fillable_transparency(self, value: float) -> None:
        self.ensure_fill_can_be_updated()
        # Word VBA allows to set up opacity (transparency) for NoFill and changes the type of fill
        # to Solid implicitly.
        if self.fill_core.dml_fill_type == DmlFillType.NoFill:
            self.fill_core = DmlSolidFill()
        self.fill_core.opacity = 1 - value

    @property
    def filled_color(self) -> Color:
        return self.fillable_fore_color

    @filled_color.setter
    def filled_color(self, value: Color) -> None:
        self.fillable_fore_color = value

    def get_pattern_type(self) -> PatternType:
        return (self.fill_core.fill_preset_pattern
                if self.fill_core.fill_type == FillTypeCore.Pattern
                else PatternType.None_)

    @property
    def gradient_style(self) -> GradientStyle:
        return self.fill_core.gradient_style

    @property
    def gradient_variant(self) -> GradientVariant:
        return self.fill_core.gradient_variant

    @property
    def join_style(self) -> JoinStyle:
        return self.stroke_core.join_style

    @join_style.setter
    def join_style(self, value: JoinStyle) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.join_style = value

    @property
    def line_fill_type(self) -> LineFillType:
        return self.stroke_core.line_fill_type

    @line_fill_type.setter
    def line_fill_type(self, value: LineFillType) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.line_fill_type = value

    @property
    def line_style(self) -> ShapeLineStyle:
        return self.stroke_core.line_style

    @line_style.setter
    def line_style(self, value: ShapeLineStyle) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.line_style = value

    @property
    def old_opacity(self) -> float:
        return 1 - self.fillable_transparency

    @old_opacity.setter
    def old_opacity(self, value: float) -> None:
        self.fillable_transparency = 1 - value

    @overload
    def one_color_gradient(self, color: DmlColor, style: GradientStyle, variant: GradientVariant, degree: float, /) -> None: ...
    @overload
    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float, /) -> None: ...
    def one_color_gradient(self, color: DmlColor | GradientStyle, style: GradientStyle | GradientVariant, variant: GradientVariant | float, degree: float = ..., /) -> None:
        if degree is ...:
            # IFillable.OneColorGradient(style, variant, degree)
            degree = variant
            variant = style
            style = color
            color = (self.fill_core.dml_color_internal.clone()
                     if self.fill_core.dml_color_internal is not None
                     else self.fillable_theme_provider.get_theme_color(ThemeColor.Accent1))
        color2 = color.clone()
        if not mathutil.are_equal(degree, 0.5):
            # Add either a Tint or Shade modifier to the second color.
            modifier = (DmlShade(degree * 2)
                        if mathutil.is_less_or_equal(degree, 0.5)
                        else DmlTint((1 - degree) * 2))
            color2.color_modifiers.append(modifier)
        self.two_color_gradient(color, color2, style, variant)

    def patterned(self, patternType: PatternType) -> None:
        self.ensure_fill_can_be_updated()
        pattern_fill = DmlPatternFill()
        pattern_fill.fill_preset_pattern = patternType
        pattern_fill.foreground_color = (self.fill_core.dml_color_internal.clone()
                                         if self.fill_core.dml_color_internal is not None
                                         else self.fillable_theme_provider.get_theme_color(ThemeColor.Accent1))
        pattern_fill.background_color = (self.fill_core.dml_color_2_internal.clone()
                                         if self.fill_core.dml_color_2_internal is not None
                                         else self.fillable_theme_provider.get_theme_color(ThemeColor.Background1))
        self.fill_core = pattern_fill

    @property
    def rotate_with_object(self) -> bool:
        return self.fill_core.rotate_with_shape

    @rotate_with_object.setter
    def rotate_with_object(self, value: bool) -> None:
        self.ensure_fill_can_be_updated()
        self.fill_core.rotate_with_shape = value

    def solid(self) -> None:
        self.ensure_fill_can_be_updated()
        if self.fill_core.dml_fill_type == DmlFillType.SolidFill:
            return
        self.fill_core = DmlSolidFill()
        # Word VBA resets back color to default in the new Solid fill.
        self.fill_core.color_2_internal = DrColor.White

    @property
    def start_arrow_length(self) -> ArrowLength:
        return self.stroke_core.start_arrow_length

    @start_arrow_length.setter
    def start_arrow_length(self, value: ArrowLength) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.start_arrow_length = value

    @property
    def start_arrow_type(self) -> ArrowType:
        return self.stroke_core.start_arrow_type

    @start_arrow_type.setter
    def start_arrow_type(self, value: ArrowType) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.start_arrow_type = value

    @property
    def start_arrow_width(self) -> ArrowWidth:
        return self.stroke_core.start_arrow_width

    @start_arrow_width.setter
    def start_arrow_width(self, value: ArrowWidth) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.start_arrow_width = value

    @property
    def stroke_back_color(self) -> DrColor:
        return self.stroke_core.color_2_internal.to_color_fix_alpha()

    @stroke_back_color.setter
    def stroke_back_color(self, value: DrColor) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.color_2_internal = value

    @property
    def stroke_base_fore_color(self) -> DrColor:
        return self.stroke_core.color_internal_unmodified.to_color_fix_alpha()

    @property
    def stroke_core(self) -> DmlOutline:
        core = self._ChartFormat__parent.outline
        core.fill.parent = self
        return core

    @stroke_core.setter
    def stroke_core(self, value: DmlOutline) -> None:
        self._ChartFormat__parent.outline = value
        if value is not None:
            value.fill.parent = self

    @property
    def stroke_fill(self) -> DmlFill:
        return self.stroke_core.fill

    @stroke_fill.setter
    def stroke_fill(self, value: DmlFill) -> None:
        self.stroke_core.fill = value

    @property
    def stroke_fore_color(self) -> DrColor:
        # Transparency/Opacity properties are stored as color alpha: return color with 0xff alpha here.
        return self.stroke_core.color_internal.to_color_fix_alpha()

    @stroke_fore_color.setter
    def stroke_fore_color(self, value: DrColor) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        # DmlNoFill doesn't store color: let's convert to a solid fill to not lost the value. The same is done
        # in IFillable.ForeColor implementation. This makes the line visible.
        if self.stroke_core.fill.dml_fill_type == DmlFillType.NoFill:
            self.stroke_core.fill = DmlSolidFill()
        self.stroke_core.color_internal = value

    @property
    def stroke_image_bytes(self) -> list[int]:
        return self.stroke_core.image_bytes

    @property
    def stroke_transparency(self) -> float:
        return 1 - self.stroke_core.opacity

    @stroke_transparency.setter
    def stroke_transparency(self, value: float) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        # Opacity/transparency is stored in DmlOutline.Fill.Opacity, but DmlNoFill cannot store it: let's
        # convert to a solid fill.
        if self.stroke_core.fill.dml_fill_type == DmlFillType.NoFill:
            self.stroke_core.fill = DmlSolidFill()
        self.stroke_core.opacity = 1 - value

    @property
    def stroke_visible(self) -> bool:
        return self.stroke_core.on

    @stroke_visible.setter
    def stroke_visible(self, value: bool) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.on = value
        if value and self.stroke_core.fill.dml_fill_type == DmlFillType.NoFill:
            self.stroke_core.fill = DmlSolidFill()

    @overload
    def two_color_gradient(self, color1: DmlColor, color2: DmlColor, style: GradientStyle, variant: GradientVariant, /) -> None: ...
    @overload
    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant, /) -> None: ...
    def two_color_gradient(self, color1: DmlColor | GradientStyle, color2: DmlColor | GradientVariant, style: GradientStyle = ..., variant: GradientVariant = ..., /) -> None:
        if style is ...:
            # IFillable.TwoColorGradient(style, variant)
            style = color1
            variant = color2
            theme_provider = self.fillable_theme_provider
            color1 = (self.fill_core.dml_color_internal.clone()
                      if self.fill_core.dml_color_internal is not None
                      else theme_provider.get_theme_color(ThemeColor.Accent1))
            color2 = (self.fill_core.dml_color_2_internal.clone()
                      if self.fill_core.dml_color_2_internal is not None
                      else theme_provider.get_theme_color(ThemeColor.Background1))
        # TwoColorGradient(color1, color2, style, variant)
        self.ensure_fill_can_be_updated()
        theme_provider = self.fillable_theme_provider
        self.fill_core = DmlGradientFill(color1, color2, style, variant, theme_provider)
        # Word VBA sets this flag, do the same.
        self.fill_core.rotate_with_shape = True

    @property
    def weight(self) -> float:
        if self.stroke_core.on and not self.stroke_core.is_weight_specified:
            # Actually weight default value depends on a chart element type. For example, it is different for
            # a line chart series. Weight is explicitly defined in chart definitions, so skip this discrepancy
            # for now.
            from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
            return ChartFormat._ChartFormat__default_weight
        return self.stroke_core.weight

    @weight.setter
    def weight(self, value: float) -> None:
        self._ChartFormat__parent.materialize_sp_pr()
        self.stroke_core.weight = value