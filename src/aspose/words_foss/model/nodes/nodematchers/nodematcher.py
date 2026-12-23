from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class NodeMatcher(ABC):
    @abstractmethod
    def is_match(self, node: "Node") -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_skip_markup_nodes(self) -> bool:
        raise NotImplementedError