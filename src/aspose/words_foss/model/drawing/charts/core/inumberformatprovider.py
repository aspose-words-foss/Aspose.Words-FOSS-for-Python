from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat


class INumberFormatProvider(ABC):
    @property
    @abstractmethod
    def is_inherited(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def num_fmt_i_number_format_provider(self) -> DmlChartNumFormat:
        raise NotImplementedError

    @num_fmt_i_number_format_provider.setter
    @abstractmethod
    def num_fmt_i_number_format_provider(self, value: DmlChartNumFormat) -> None:
        raise NotImplementedError