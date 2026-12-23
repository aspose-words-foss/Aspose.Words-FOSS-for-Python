from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class IFieldResultFormatApplier(ABC):
    @abstractmethod
    def apply_format(self, result: "NodeRange") -> None:
        raise NotImplementedError