from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class IFieldFakeResultNodeModifier(ABC):
    @abstractmethod
    def modify(self, node: Node) -> None:
        raise NotImplementedError