from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder


class IFieldBuildingBlock(ABC):
    @abstractmethod
    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        raise NotImplementedError