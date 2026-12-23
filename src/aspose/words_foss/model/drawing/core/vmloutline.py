from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.istroke import IStroke
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    LineFillType = _lazy_import(globals(), 'LineFillType', 'aspose.words_foss.model.drawing.core.linefilltype', 'LineFillType')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class VmlOutline(IStroke):
    def __init__(self, shape: "Shape") -> None:
        self.__shape: "Shape" = shape

    @property
    def color_2_internal(self) -> DrColor:
        return self.fetch_attr(shapeattr.LineBackColor)

    @color_2_internal.setter
    def color_2_internal(self, value: DrColor) -> None:
        self.set_attr(shapeattr.LineBackColor, value)

    @property
    def color_internal(self) -> DrColor:
        return self.fetch_attr(shapeattr.LineColor)

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.set_attr(shapeattr.LineColor, value)

    @property
    def color_internal_unmodified(self) -> DrColor:
        return self.color_internal

    @property
    def dash_style(self) -> DashStyle:
        return DashStyle(self.fetch_attr(shapeattr.LineDashStyle))

    @dash_style.setter
    def dash_style(self, value: DashStyle) -> None:
        self.set_attr(shapeattr.LineDashStyle, value)

    @property
    def end_arrow_length(self) -> ArrowLength:
        return ArrowLength(self.fetch_attr(shapeattr.LineEndArrowLength))

    @end_arrow_length.setter
    def end_arrow_length(self, value: ArrowLength) -> None:
        self.set_attr(shapeattr.LineEndArrowLength, value)

    @property
    def end_arrow_type(self) -> ArrowType:
        return ArrowType(self.fetch_attr(shapeattr.LineEndArrow))

    @end_arrow_type.setter
    def end_arrow_type(self, value: ArrowType) -> None:
        self.set_attr(shapeattr.LineEndArrow, value)

    @property
    def end_arrow_width(self) -> ArrowWidth:
        return ArrowWidth(self.fetch_attr(shapeattr.LineEndArrowWidth))

    @end_arrow_width.setter
    def end_arrow_width(self, value: ArrowWidth) -> None:
        self.set_attr(shapeattr.LineEndArrowWidth, value)

    @property
    def end_cap(self) -> EndCap:
        return EndCap(self.fetch_attr(shapeattr.LineEndCapStyle))

    @end_cap.setter
    def end_cap(self, value: EndCap) -> None:
        self.set_attr(shapeattr.LineEndCapStyle, value)

    def fetch_attr(self, key: int) -> object:
        return self.__shape.fetch_shape_attr_internal(key)

    @property
    def image_bytes(self) -> list[int]:
        return self.fetch_attr(shapeattr.LineImageBytes)

    @property
    def join_style(self) -> JoinStyle:
        return JoinStyle(self.fetch_attr(shapeattr.LineJoinStyle))

    @join_style.setter
    def join_style(self, value: JoinStyle) -> None:
        self.set_attr(shapeattr.LineJoinStyle, value)

    @property
    def line_fill_type(self) -> LineFillType:
        return LineFillType(self.fetch_attr(shapeattr.LineFillType))

    @line_fill_type.setter
    def line_fill_type(self, value: LineFillType) -> None:
        self.set_attr(shapeattr.LineFillType, value)

    @property
    def line_style(self) -> ShapeLineStyle:
        return ShapeLineStyle(self.fetch_attr(shapeattr.LineStyle))

    @line_style.setter
    def line_style(self, value: ShapeLineStyle) -> None:
        self.set_attr(shapeattr.LineStyle, value)

    @property
    def on(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LineOn)) and bool(
            self.fetch_attr(shapeattr.GeometryLineOK)
        )

    @on.setter
    def on(self, value: bool) -> None:
        self.set_attr(shapeattr.LineOn, value)
        self.set_attr(shapeattr.GeometryLineOK, value)

    @property
    def opacity(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self.fetch_attr(shapeattr.LineOpacity))
        )

    @opacity.setter
    def opacity(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.LineOpacity, convertutilcore.double_to_fixed(value))

    def set_attr(self, key: int, value: object) -> None:
        self.__shape.set_shape_attr_internal(key, value)

    @property
    def start_arrow_length(self) -> ArrowLength:
        return ArrowLength(self.fetch_attr(shapeattr.LineStartArrowLength))

    @start_arrow_length.setter
    def start_arrow_length(self, value: ArrowLength) -> None:
        self.set_attr(shapeattr.LineStartArrowLength, value)

    @property
    def start_arrow_type(self) -> ArrowType:
        return ArrowType(self.fetch_attr(shapeattr.LineStartArrow))

    @start_arrow_type.setter
    def start_arrow_type(self, value: ArrowType) -> None:
        self.set_attr(shapeattr.LineStartArrow, value)

    @property
    def start_arrow_width(self) -> ArrowWidth:
        return ArrowWidth(self.fetch_attr(shapeattr.LineStartArrowWidth))

    @start_arrow_width.setter
    def start_arrow_width(self, value: ArrowWidth) -> None:
        self.set_attr(shapeattr.LineStartArrowWidth, value)

    @property
    def stroke_fill(self) -> DmlFill:
        return None

    @stroke_fill.setter
    def stroke_fill(self, value: DmlFill) -> None:
        raise InvalidOperationException("Object doesn't support this action.")

    @property
    def weight(self) -> float:
        return convertutilcore.emu_to_point(int(self.fetch_attr(shapeattr.LineWidth)))

    @weight.setter
    def weight(self, value: float) -> None:
        if value < 0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.LineWidth, convertutilcore.point_to_emu(value))