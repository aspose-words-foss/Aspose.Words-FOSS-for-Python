from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class IWatermarkProvider(ABC):
    @abstractmethod
    def add(self, watermark: "Shape") -> None:
        raise NotImplementedError

    @abstractmethod
    def get(self) -> "Shape":
        raise NotImplementedError

    @abstractmethod
    def remove(self) -> None:
        raise NotImplementedError