from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle


class IDmlCommonShapePrSource(ABC):
    @property
    @abstractmethod
    def fill(self) -> "DmlFill":
        raise NotImplementedError

    @fill.setter
    @abstractmethod
    def fill(self, value: "DmlFill") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def outline(self) -> "DmlOutline":
        raise NotImplementedError

    @outline.setter
    @abstractmethod
    def outline(self, value: "DmlOutline") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def style(self) -> "DmlShapeStyle":
        raise NotImplementedError

    @style.setter
    @abstractmethod
    def style(self, value: "DmlShapeStyle") -> None:
        raise NotImplementedError