from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from dotnet.drawing import Color
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.joinstyle import JoinStyle
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.textpath import TextPath


class Shape_partial_part_4:
    @property
    def dash_style(self) -> DashStyle:
        return self.stroke_core.dash_style

    @dash_style.setter
    def dash_style(self, value: DashStyle) -> None:
        self.stroke_core.dash_style = value

    @property
    def end_arrow_length(self) -> ArrowLength:
        return self.stroke_core.end_arrow_length

    @end_arrow_length.setter
    def end_arrow_length(self, value: ArrowLength) -> None:
        self.stroke_core.end_arrow_length = value

    @property
    def end_arrow_type(self) -> ArrowType:
        return self.stroke_core.end_arrow_type

    @end_arrow_type.setter
    def end_arrow_type(self, value: ArrowType) -> None:
        self.stroke_core.end_arrow_type = value

    @property
    def end_arrow_width(self) -> ArrowWidth:
        return self.stroke_core.end_arrow_width

    @end_arrow_width.setter
    def end_arrow_width(self, value: ArrowWidth) -> None:
        self.stroke_core.end_arrow_width = value

    @property
    def end_cap(self) -> EndCap:
        return self.stroke_core.end_cap

    @end_cap.setter
    def end_cap(self, value: EndCap) -> None:
        self.stroke_core.end_cap = value

    @property
    def first_paragraph(self) -> Paragraph:
        return self.get_child(NodeType.Paragraph, 0, False)

    @property
    def join_style(self) -> JoinStyle:
        return self.stroke_core.join_style

    @join_style.setter
    def join_style(self, value: JoinStyle) -> None:
        self.stroke_core.join_style = value

    @property
    def last_paragraph(self) -> Paragraph:
        return self.get_child(NodeType.Paragraph, -1, False)

    @property
    def line_fill_type(self) -> LineFillType:
        return self.stroke_core.line_fill_type

    @line_fill_type.setter
    def line_fill_type(self, value: LineFillType) -> None:
        self.stroke_core.line_fill_type = value

    @property
    def line_style(self) -> ShapeLineStyle:
        return self.stroke_core.line_style

    @line_style.setter
    def line_style(self, value: ShapeLineStyle) -> None:
        self.stroke_core.line_style = value

    @property
    def shadow_enabled(self) -> bool:
        return self.graphic_data.shadow_enabled

    @property
    def start_arrow_length(self) -> ArrowLength:
        return self.stroke_core.start_arrow_length

    @start_arrow_length.setter
    def start_arrow_length(self, value: ArrowLength) -> None:
        self.stroke_core.start_arrow_length = value

    @property
    def start_arrow_type(self) -> ArrowType:
        return self.stroke_core.start_arrow_type

    @start_arrow_type.setter
    def start_arrow_type(self, value: ArrowType) -> None:
        self.stroke_core.start_arrow_type = value

    @property
    def start_arrow_width(self) -> ArrowWidth:
        return self.stroke_core.start_arrow_width

    @start_arrow_width.setter
    def start_arrow_width(self, value: ArrowWidth) -> None:
        self.stroke_core.start_arrow_width = value

    @property
    def story_type(self) -> StoryType:
        return StoryType.Textbox

    @property
    def stroke_color(self) -> Color:
        return self.stroke.color

    @stroke_color.setter
    def stroke_color(self, value: Color) -> None:
        self.stroke.color = value

    @property
    def stroke_fill(self) -> DmlFill:
        return self.stroke_core.stroke_fill

    @stroke_fill.setter
    def stroke_fill(self, value: DmlFill) -> None:
        self.stroke_core.stroke_fill = value

    @property
    def stroke_image_bytes(self) -> list[int]:
        return self.stroke_core.image_bytes

    @property
    def stroke_transparency(self) -> float:
        return 1 - self.stroke_core.opacity

    @stroke_transparency.setter
    def stroke_transparency(self, value: float) -> None:
        self.stroke_core.opacity = 1 - value

    @property
    def stroke_weight(self) -> float:
        return self.stroke.weight

    @stroke_weight.setter
    def stroke_weight(self, value: float) -> None:
        self.stroke.weight = value

    @property
    def stroked(self) -> bool:
        return self.stroke.on

    @stroked.setter
    def stroked(self, value: bool) -> None:
        self.stroke.on = value

    @property
    def text_path(self) -> TextPath:
        return self.graphic_data.text_path

    @property
    def weight(self) -> float:
        return self.stroke_core.weight

    @weight.setter
    def weight(self, value: float) -> None:
        self.stroke_core.weight = value