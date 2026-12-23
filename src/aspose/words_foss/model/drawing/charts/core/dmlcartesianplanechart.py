from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
else:
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')


class DmlCartesianPlaneChart(DmlChart, IDmlChart2D):
    def __init__(self) -> None:
        super().__init__()
        self.__ax_x: ChartAxis = None
        self.__ax_y: ChartAxis = None

    @property
    def ax_id_x(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.AxIdX))

    @property
    def ax_id_y(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.AxIdY))

    @property
    def ax_x(self) -> ChartAxis:
        if self.__ax_x is None:
            self.__ax_x = self.plot_area.get_cross_axis(self.ax_id_y, self.ax_id_x)
        return self.__ax_x

    @ax_x.setter
    def ax_x(self, value: ChartAxis) -> None:
        self.__ax_x = value

    @property
    def ax_y(self) -> ChartAxis:
        if self.__ax_y is None:
            self.__ax_y = self.plot_area.get_axis(self.ax_id_y)
        return self.__ax_y

    @ax_y.setter
    def ax_y(self, value: ChartAxis) -> None:
        self.__ax_y = value

    def clone(self) -> DmlChart:
        lhs = super().clone()
        lhs.__ax_x = None
        lhs.__ax_y = None
        return lhs