from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill


class IDmlFillProvider(ABC):

    @abstractmethod
    def find_drawable_fill_in_parents(self) -> "DmlFill":
        raise NotImplementedError