from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext


class INrxVmlReader(ABC):
    @abstractmethod
    def read(self, context: IVmlShapeReaderContext) -> "list[ShapeBase]":
        from aspose.words_foss.model.drawing.shapebase import ShapeBase  # noqa: F401
        raise NotImplementedError