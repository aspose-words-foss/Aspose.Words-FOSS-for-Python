from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr


class IVmlShapeTypeReader(ABC):
    @abstractmethod
    def read_shape_type(self, shapeTypeXml: str) -> ShapePr:
        raise NotImplementedError