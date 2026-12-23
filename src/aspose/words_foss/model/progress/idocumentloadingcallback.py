from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.progress.documentloadingargs import DocumentLoadingArgs


class IDocumentLoadingCallback(ABC):

    @abstractmethod
    def notify(self, args: DocumentLoadingArgs) -> None:
        raise NotImplementedError