from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.documentpartsavingargs import DocumentPartSavingArgs


class IDocumentPartSavingCallback(ABC):
    @abstractmethod
    def document_part_saving(self, args: DocumentPartSavingArgs) -> None:
        raise NotImplementedError