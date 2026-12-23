from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class INrxDmlReader(ABC):
    @abstractmethod
    def read_drawing(self, runPr: "RunPr") -> "ShapeBase":
        raise NotImplementedError