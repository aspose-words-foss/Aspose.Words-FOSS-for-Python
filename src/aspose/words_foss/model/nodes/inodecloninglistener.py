from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class INodeCloningListener(ABC):
    @abstractmethod
    def notify_node_cloned(self, source: "Node", clone: "Node") -> None:
        raise NotImplementedError