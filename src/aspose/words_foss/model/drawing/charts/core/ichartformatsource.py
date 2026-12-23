from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class IChartFormatSource(ABC):
    @property
    @abstractmethod
    def fill(self) -> "DmlFill":
        raise NotImplementedError

    @fill.setter
    @abstractmethod
    def fill(self, value: "DmlFill") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_fill_supported(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_format_defined(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def materialize_sp_pr(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def outline(self) -> "DmlOutline":
        raise NotImplementedError

    @outline.setter
    @abstractmethod
    def outline(self, value: "DmlOutline") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shape_type(self) -> ChartShapeType:
        raise NotImplementedError

    @shape_type.setter
    @abstractmethod
    def shape_type(self, value: ChartShapeType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def theme_provider(self) -> IThemeProvider:
        raise NotImplementedError