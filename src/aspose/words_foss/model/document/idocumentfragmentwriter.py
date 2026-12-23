from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class IDocumentFragmentWriter(ABC):

    @abstractmethod
    def save_to_string(self, node: "Node") -> str:
        raise NotImplementedError