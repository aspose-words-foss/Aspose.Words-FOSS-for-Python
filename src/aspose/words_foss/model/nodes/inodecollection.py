from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node


class INodeCollection(ABC):

    @property
    @abstractmethod
    def container(self) -> "CompositeNode":
        raise NotImplementedError

    @abstractmethod
    def get_current_node(self) -> "Node":
        raise NotImplementedError

    @abstractmethod
    def get_next_matching_node(self, curNode: "Node") -> "Node":
        raise NotImplementedError