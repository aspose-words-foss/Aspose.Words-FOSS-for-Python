from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis


class IDmlChart2D(ABC):
    @property
    @abstractmethod
    def ax_id_x(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def ax_id_y(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def ax_x(self) -> "ChartAxis":
        raise NotImplementedError

    @ax_x.setter
    @abstractmethod
    def ax_x(self, value: "ChartAxis") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def ax_y(self) -> "ChartAxis":
        raise NotImplementedError

    @ax_y.setter
    @abstractmethod
    def ax_y(self, value: "ChartAxis") -> None:
        raise NotImplementedError