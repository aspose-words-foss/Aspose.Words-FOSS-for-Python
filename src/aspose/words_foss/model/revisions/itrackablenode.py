from __future__ import annotations
from abc import abstractmethod

from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.editrevision import EditRevision


class ITrackableNode(IMoveTrackableNode):
    @property
    @abstractmethod
    def delete_revision(self) -> EditRevision:
        raise NotImplementedError

    @delete_revision.setter
    @abstractmethod
    def delete_revision(self, value: EditRevision) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def insert_revision(self) -> EditRevision:
        raise NotImplementedError

    @insert_revision.setter
    @abstractmethod
    def insert_revision(self, value: EditRevision) -> None:
        raise NotImplementedError