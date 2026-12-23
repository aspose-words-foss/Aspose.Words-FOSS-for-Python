from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext


class IDmlColorModifier(ABC):
    @abstractmethod
    def clone(self) -> IDmlColorModifier:
        raise NotImplementedError

    @property
    @abstractmethod
    def modifier_type(self) -> DmlColorModifierType:
        raise NotImplementedError

    @abstractmethod
    def modify(self, color: DrColor) -> DrColor:
        raise NotImplementedError

    @abstractmethod
    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        raise NotImplementedError