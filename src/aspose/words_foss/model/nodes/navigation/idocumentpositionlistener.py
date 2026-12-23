from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement


class IDocumentPositionListener(ABC):

    @abstractmethod
    def notify_moved(self, movement: DocumentPositionMovement) -> None:
        raise NotImplementedError