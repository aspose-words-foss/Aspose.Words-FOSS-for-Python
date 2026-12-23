from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor


class IDmlColorable(ABC):
    @abstractmethod
    def apply_style_color(self, styleColor: "DmlColor") -> None:
        raise NotImplementedError