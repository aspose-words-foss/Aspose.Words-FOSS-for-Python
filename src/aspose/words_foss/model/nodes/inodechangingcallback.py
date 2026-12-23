from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs


class INodeChangingCallback(ABC):
    @abstractmethod
    def node_inserted(self, args: NodeChangingArgs) -> None:
        raise NotImplementedError

    @abstractmethod
    def node_inserting(self, args: NodeChangingArgs) -> None:
        raise NotImplementedError

    @abstractmethod
    def node_removed(self, args: NodeChangingArgs) -> None:
        raise NotImplementedError

    @abstractmethod
    def node_removing(self, args: NodeChangingArgs) -> None:
        raise NotImplementedError