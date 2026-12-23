from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.joinstyle import JoinStyle
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill


class IStroke(ABC):
    @property
    @abstractmethod
    def color_2_internal(self) -> DrColor:
        raise NotImplementedError

    @color_2_internal.setter
    @abstractmethod
    def color_2_internal(self, value: DrColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color_internal(self) -> DrColor:
        raise NotImplementedError

    @color_internal.setter
    @abstractmethod
    def color_internal(self, value: DrColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color_internal_unmodified(self) -> DrColor:
        raise NotImplementedError

    @property
    @abstractmethod
    def dash_style(self) -> DashStyle:
        raise NotImplementedError

    @dash_style.setter
    @abstractmethod
    def dash_style(self, value: DashStyle) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def end_arrow_length(self) -> ArrowLength:
        raise NotImplementedError

    @end_arrow_length.setter
    @abstractmethod
    def end_arrow_length(self, value: ArrowLength) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def end_arrow_type(self) -> ArrowType:
        raise NotImplementedError

    @end_arrow_type.setter
    @abstractmethod
    def end_arrow_type(self, value: ArrowType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def end_arrow_width(self) -> ArrowWidth:
        raise NotImplementedError

    @end_arrow_width.setter
    @abstractmethod
    def end_arrow_width(self, value: ArrowWidth) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def end_cap(self) -> EndCap:
        raise NotImplementedError

    @end_cap.setter
    @abstractmethod
    def end_cap(self, value: EndCap) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def image_bytes(self) -> list[int]:
        raise NotImplementedError

    @property
    @abstractmethod
    def join_style(self) -> JoinStyle:
        raise NotImplementedError

    @join_style.setter
    @abstractmethod
    def join_style(self, value: JoinStyle) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def line_fill_type(self) -> LineFillType:
        raise NotImplementedError

    @line_fill_type.setter
    @abstractmethod
    def line_fill_type(self, value: LineFillType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def line_style(self) -> ShapeLineStyle:
        raise NotImplementedError

    @line_style.setter
    @abstractmethod
    def line_style(self, value: ShapeLineStyle) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def on(self) -> bool:
        raise NotImplementedError

    @on.setter
    @abstractmethod
    def on(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def opacity(self) -> float:
        raise NotImplementedError

    @opacity.setter
    @abstractmethod
    def opacity(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def start_arrow_length(self) -> ArrowLength:
        raise NotImplementedError

    @start_arrow_length.setter
    @abstractmethod
    def start_arrow_length(self, value: ArrowLength) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def start_arrow_type(self) -> ArrowType:
        raise NotImplementedError

    @start_arrow_type.setter
    @abstractmethod
    def start_arrow_type(self, value: ArrowType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def start_arrow_width(self) -> ArrowWidth:
        raise NotImplementedError

    @start_arrow_width.setter
    @abstractmethod
    def start_arrow_width(self, value: ArrowWidth) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def stroke_fill(self) -> "DmlFill":
        raise NotImplementedError

    @stroke_fill.setter
    @abstractmethod
    def stroke_fill(self, value: "DmlFill") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def weight(self) -> float:
        raise NotImplementedError

    @weight.setter
    @abstractmethod
    def weight(self, value: float) -> None:
        raise NotImplementedError