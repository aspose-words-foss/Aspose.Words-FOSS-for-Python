from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart


class IChartSeriesSource(ABC):

    @abstractmethod
    def clear(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def destination_chart(self) -> "DmlChart":
        raise NotImplementedError

    @abstractmethod
    def remove_at(self, index: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def series_list(self) -> "list[ChartSeries]":
        raise NotImplementedError