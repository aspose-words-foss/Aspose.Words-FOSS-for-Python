from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.progress.documentsavingargs import DocumentSavingArgs


class IDocumentSavingCallback(ABC):
    @abstractmethod
    def notify(self, args: DocumentSavingArgs) -> None:
        raise NotImplementedError