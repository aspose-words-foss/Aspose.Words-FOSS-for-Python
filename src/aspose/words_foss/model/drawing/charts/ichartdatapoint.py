from abc import ABC, abstractmethod


class IChartDataPoint(ABC):
    @property
    @abstractmethod
    def bubble_3_d(self) -> bool:
        raise NotImplementedError

    @bubble_3_d.setter
    @abstractmethod
    def bubble_3_d(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def explosion(self) -> int:
        raise NotImplementedError

    @explosion.setter
    @abstractmethod
    def explosion(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def invert_if_negative(self) -> bool:
        raise NotImplementedError

    @invert_if_negative.setter
    @abstractmethod
    def invert_if_negative(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def marker(self) -> "ChartMarker":
        from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker  # noqa: F401
        raise NotImplementedError

    bubble_3d = bubble_3_d
