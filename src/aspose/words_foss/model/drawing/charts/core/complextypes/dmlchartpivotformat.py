from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')


class DmlChartPivotFormat(DmlExtensionListSource):
    def __init__(self, themeProvider: IThemeProvider) -> None:
        super().__init__()
        self.__theme_provider: IThemeProvider = themeProvider
        self.__d_lbl: ChartDataLabel | None = None
        self.__index: int = 0
        self.__marker: ChartMarker | None = None
        self.__sp_pr: DmlChartSpPr | None = None
        self.__tx_pr: DmlChartTxPr | None = None

    def clone(self) -> DmlChartPivotFormat:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__d_lbl is not None:
            lhs.__d_lbl = self.__d_lbl.clone()

        if self.__marker is not None:
            lhs.__marker = self.__marker.clone()

        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def d_lbl(self) -> ChartDataLabel:
        return self.__d_lbl

    @d_lbl.setter
    def d_lbl(self, value: ChartDataLabel) -> None:
        self.__d_lbl = value

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    @property
    def marker(self) -> ChartMarker:
        if self.__marker is None:
            self.__marker = ChartMarker(self.__theme_provider)

        return self.__marker

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()

        return self.__tx_pr