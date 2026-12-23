from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore

if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext


class IDmlBlipFillMode(ABC):
    @abstractmethod
    def clone(self) -> "IDmlBlipFillMode":
        raise NotImplementedError

    @property
    @abstractmethod
    def fill_type(self) -> FillTypeCore:
        raise NotImplementedError

    @property
    @abstractmethod
    def has_offsets(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def write(self, writer: "IDmlShapeWriterContext") -> None:
        raise NotImplementedError