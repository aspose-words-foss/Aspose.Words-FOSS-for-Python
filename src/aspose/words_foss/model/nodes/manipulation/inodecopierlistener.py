from __future__ import annotations
from abc import abstractmethod

from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class INodeCopierListener(INodeCloningListener):
    @abstractmethod
    def notify_node_range_copied(self, sourceRange: NodeRange, insertedRange: NodeRange) -> None:
        raise NotImplementedError