from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.charttype import ChartType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.wraptype import WrapType

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.drawing.shape import Shape


class IChartInserter(ABC):
    @abstractmethod
    def create_chart_space(
        self, chartType: ChartType, document: "Document"
    ) -> "DmlChartSpace":
        raise NotImplementedError

    @abstractmethod
    def insert_chart(
        self,
        chartType: ChartType,
        chartStyle: ChartStyle,
        horzPos: RelativeHorizontalPosition,
        left: float,
        vertPos: RelativeVerticalPosition,
        top: float,
        width: float,
        height: float,
        wrapType: WrapType,
        documentBuilder: "DocumentBuilder",
    ) -> "Shape":
        raise NotImplementedError

    @abstractmethod
    def read_preset_chart(
        self,
        chartSpace: "DmlChartSpace",
        chartType: ChartType,
        documentVersion: int,
    ) -> None:
        raise NotImplementedError