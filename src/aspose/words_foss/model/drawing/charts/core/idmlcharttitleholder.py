from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition import TitlePosition

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle


class IDmlChartTitleHolder(ABC):
    @property
    @abstractmethod
    def chart_space(self) -> "DmlChartSpace":
        raise NotImplementedError

    @property
    @abstractmethod
    def dc_title(self) -> "DmlChartTitle":
        raise NotImplementedError

    @dc_title.setter
    @abstractmethod
    def dc_title(self, value: "DmlChartTitle") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def default_displayed_font_size(self) -> float:
        raise NotImplementedError

    @property
    @abstractmethod
    def default_font_size(self) -> float:
        raise NotImplementedError

    @property
    @abstractmethod
    def default_title_text(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_relative_font_size(self, chartFontSize: int) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_visible(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def style_item(self) -> DmlChartStyleItem:
        raise NotImplementedError

    @property
    @abstractmethod
    def title_deleted(self) -> bool:
        raise NotImplementedError

    @title_deleted.setter
    @abstractmethod
    def title_deleted(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def title_position(self) -> TitlePosition:
        raise NotImplementedError