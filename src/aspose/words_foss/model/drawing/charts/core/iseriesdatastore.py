from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartxvalue import ChartXValue
    from aspose.words_foss.model.drawing.charts.chartxvaluetype import ChartXValueType
    from aspose.words_foss.model.drawing.charts.chartyvalue import ChartYValue
    from aspose.words_foss.model.drawing.charts.chartyvaluetype import ChartYValueType


class ISeriesDataStore(ABC):

    @property
    @abstractmethod
    def bubble_size_format_code(self) -> str:
        raise NotImplementedError

    @bubble_size_format_code.setter
    @abstractmethod
    def bubble_size_format_code(self, value: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def change_bubble_size(self, bubbleSize: float, index: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def change_x_value(self, xValue: ChartXValue, index: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def change_y_value(self, yValue: ChartYValue, index: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_bubble_size(self, index: int) -> float:
        raise NotImplementedError

    @abstractmethod
    def get_x_value(self, index: int, valueType: ChartXValueType) -> ChartXValue:
        raise NotImplementedError

    @abstractmethod
    def get_y_value(self, index: int, valueType: ChartYValueType) -> ChartYValue:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_bubble_size_supported(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_x_value_supported(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_y_value_supported(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def value_count(self) -> int:
        raise NotImplementedError

    @value_count.setter
    @abstractmethod
    def value_count(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def x_format_code(self) -> str:
        raise NotImplementedError

    @x_format_code.setter
    @abstractmethod
    def x_format_code(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def x_value_type(self) -> ChartXValueType:
        raise NotImplementedError

    @x_value_type.setter
    @abstractmethod
    def x_value_type(self, value: ChartXValueType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def y_format_code(self) -> str:
        raise NotImplementedError

    @y_format_code.setter
    @abstractmethod
    def y_format_code(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def y_value_type(self) -> ChartYValueType:
        raise NotImplementedError

    @y_value_type.setter
    @abstractmethod
    def y_value_type(self, value: ChartYValueType) -> None:
        raise NotImplementedError