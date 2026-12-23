from __future__ import annotations
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


class Stroke_partial_part_1:
    @property
    def back_tint_and_shade(self) -> float:
        return self.fillable_back_tint_and_shade

    @back_tint_and_shade.setter
    def back_tint_and_shade(self, value: float) -> None:
        self.fillable_back_tint_and_shade = value

    @property
    def color(self) -> Color:
        return self.fore_color

    @color.setter
    def color(self, value: Color) -> None:
        self.fore_color = value

    @property
    def dash_style(self) -> DashStyle:
        return self._Stroke__parent.dash_style

    @dash_style.setter
    def dash_style(self, value: DashStyle) -> None:
        self._Stroke__parent.dash_style = value

    @property
    def end_arrow_length(self) -> ArrowLength:
        return self._Stroke__parent.end_arrow_length

    @end_arrow_length.setter
    def end_arrow_length(self, value: ArrowLength) -> None:
        self._Stroke__parent.end_arrow_length = value

    @property
    def end_arrow_type(self) -> ArrowType:
        return self._Stroke__parent.end_arrow_type

    @end_arrow_type.setter
    def end_arrow_type(self, value: ArrowType) -> None:
        self._Stroke__parent.end_arrow_type = value

    @property
    def end_arrow_width(self) -> ArrowWidth:
        return self._Stroke__parent.end_arrow_width

    @end_arrow_width.setter
    def end_arrow_width(self, value: ArrowWidth) -> None:
        self._Stroke__parent.end_arrow_width = value

    @property
    def end_cap(self) -> EndCap:
        return self._Stroke__parent.end_cap

    @end_cap.setter
    def end_cap(self, value: EndCap) -> None:
        self._Stroke__parent.end_cap = value

    @property
    def fillable_back_tint_and_shade(self) -> float:
        return self._Stroke__parent.stroke_back_tint_and_shade if self.fillable_visible else 0.0

    @fillable_back_tint_and_shade.setter
    def fillable_back_tint_and_shade(self, value: float) -> None:
        self._Stroke__parent.stroke_back_tint_and_shade = value

    @property
    def fillable_fore_tint_and_shade(self) -> float:
        return self._Stroke__parent.stroke_fore_tint_and_shade if self.fillable_visible else 0.0

    @fillable_fore_tint_and_shade.setter
    def fillable_fore_tint_and_shade(self, value: float) -> None:
        self._Stroke__parent.stroke_fore_tint_and_shade = value

    @property
    def fillable_transparency(self) -> float:
        return self._Stroke__parent.stroke_transparency

    @fillable_transparency.setter
    def fillable_transparency(self, value: float) -> None:
        self._Stroke__parent.stroke_transparency = value

    @property
    def fore_color(self) -> Color:
        return self.color_internal.to_native_color()

    @fore_color.setter
    def fore_color(self, value: Color) -> None:
        self.color_internal = DrColor.from_native_color(value)

    @property
    def fore_tint_and_shade(self) -> float:
        return self.fillable_fore_tint_and_shade

    @fore_tint_and_shade.setter
    def fore_tint_and_shade(self, value: float) -> None:
        self.fillable_fore_tint_and_shade = value

    @property
    def join_style(self) -> JoinStyle:
        return self._Stroke__parent.join_style

    @join_style.setter
    def join_style(self, value: JoinStyle) -> None:
        self._Stroke__parent.join_style = value

    @property
    def line_style(self) -> ShapeLineStyle:
        return self._Stroke__parent.line_style

    @line_style.setter
    def line_style(self, value: ShapeLineStyle) -> None:
        self._Stroke__parent.line_style = value

    @property
    def old_opacity(self) -> float:
        return 1 - self.fillable_transparency

    @old_opacity.setter
    def old_opacity(self, value: float) -> None:
        self.fillable_transparency = 1 - value

    @property
    def opacity(self) -> float:
        return 1 - self.transparency

    @opacity.setter
    def opacity(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Opacity")
        self.transparency = 1 - value

    @property
    def start_arrow_length(self) -> ArrowLength:
        return self._Stroke__parent.start_arrow_length

    @start_arrow_length.setter
    def start_arrow_length(self, value: ArrowLength) -> None:
        self._Stroke__parent.start_arrow_length = value

    @property
    def start_arrow_type(self) -> ArrowType:
        return self._Stroke__parent.start_arrow_type

    @start_arrow_type.setter
    def start_arrow_type(self, value: ArrowType) -> None:
        self._Stroke__parent.start_arrow_type = value

    @property
    def start_arrow_width(self) -> ArrowWidth:
        return self._Stroke__parent.start_arrow_width

    @start_arrow_width.setter
    def start_arrow_width(self, value: ArrowWidth) -> None:
        self._Stroke__parent.start_arrow_width = value

    @property
    def transparency(self) -> float:
        return self._Stroke__parent.stroke_transparency

    @transparency.setter
    def transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Transparency")
        self._Stroke__parent.stroke_transparency = value

    @property
    def weight(self) -> float:
        return self._Stroke__parent.weight

    @weight.setter
    def weight(self, value: float) -> None:
        self._Stroke__parent.weight = value