from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class INodeModifier(ABC):
    @abstractmethod
    def modify(self, referenceNode: "Node", nodeToModify: "Node", modifyChildren: bool, cloningListener: INodeCloningListener) -> "Node":
        raise NotImplementedError