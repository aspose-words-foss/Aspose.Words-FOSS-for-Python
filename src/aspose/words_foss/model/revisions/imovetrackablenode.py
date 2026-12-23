from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision


class IMoveTrackableNode(ABC):

    @property
    @abstractmethod
    def move_from_revision(self) -> MoveRevision:
        raise NotImplementedError

    @move_from_revision.setter
    @abstractmethod
    def move_from_revision(self, value: MoveRevision) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def move_to_revision(self) -> MoveRevision:
        raise NotImplementedError

    @move_to_revision.setter
    @abstractmethod
    def move_to_revision(self, value: MoveRevision) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_move_revisions(self) -> None:
        raise NotImplementedError