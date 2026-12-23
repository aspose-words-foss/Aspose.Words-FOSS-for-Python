from __future__ import annotations

from abc import ABC, abstractmethod

from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext


class IDmlGradient(ABC):
    @property
    @abstractmethod
    def are_colors_in_reverse_order(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def clone(self) -> IDmlGradient:
        raise NotImplementedError

    @abstractmethod
    def get_gradient_variant(self, gradientStops: list[DmlGradientStop]) -> GradientVariant:
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_style(self) -> GradientStyle:
        raise NotImplementedError

    @abstractmethod
    def write(self, writer: IDmlShapeWriterContext, isTextEffect: bool) -> None:
        raise NotImplementedError