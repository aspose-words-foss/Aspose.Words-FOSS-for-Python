from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
else:
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    ChartAxis = _lazy_import(globals(), 'ChartAxis', 'aspose.words_foss.model.drawing.charts.chartaxis', 'ChartAxis')
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')


class DmlChartExChart(DmlCartesianPlaneChart):

    def __init__(self) -> None:
        super().__init__()
        self.__stub_x_id: int = -2147483648
        self.__stub_y_id: int = -2147483648
        self.__is_default_x_set: bool = False

    @property
    def ax_x(self) -> ChartAxis:
        if self.series_type == ChartSeriesType.Funnel:
            axis = self.plot_area.get_axis(self.ax_id_x)
        else:
            axis = self.plot_area.get_cross_axis(self.ax_id_y, self.ax_id_x)

        if axis is None:
            stub_x_axis = ChartAxis(ChartAxisType.Category, self, self.document, True)
            stub_x_axis.ax_id = self.ax_id_x
            stub_x_axis.plot_area = self.plot_area
            self.plot_area.add_axis(stub_x_axis)
            self.__stub_x_id = stub_x_axis.ax_id
            axis = stub_x_axis

        if not self.__is_default_x_set:
            self.set_x_defaults(axis)

        return axis

    @property
    def ax_y(self) -> ChartAxis:
        is_funnel = self.series_type == ChartSeriesType.Funnel
        if is_funnel:
            axis = self.plot_area.get_axis(1 if self.ax_id_x == 0 else 0)
        else:
            axis = self.plot_area.get_axis(self.ax_id_y)

        if axis is None:
            stub_y_axis = ChartAxis(ChartAxisType.Value, self, self.document, True)
            self.__stub_y_id = 1 if self.ax_id_x == 0 else 0
            stub_y_axis.ax_id = self.__stub_y_id
            stub_y_axis.plot_area = self.plot_area
            stub_y_axis.hidden = True
            stub_y_axis.ax_pos = AxisPosition.Bottom if is_funnel else AxisPosition.Left
            self.plot_area.add_axis(stub_y_axis)
            axis = stub_y_axis

        return axis

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.ChartExChart

    def clone(self) -> DmlChart:
        lhs = super().clone()

        return lhs

    @property
    def default_series_type(self) -> ChartSeriesType:
        # Cannot determine series type because it is defined using ChartSeries.LayoutType.
        return ChartSeriesType.BoxAndWhisker

    def is_stub_axis(self, axId: int) -> bool:
        return (self.__stub_x_id == axId) or (self.__stub_y_id == axId)

    def set_x_defaults(self, axis: ChartAxis) -> None:
        if self.series_type == ChartSeriesType.Funnel:
            axis.ax_pos = AxisPosition.Left
            axis.cross_ax = 0 if axis.ax_id == 1 else 1
            axis.reverse_order = True
        else:
            axis.ax_pos = AxisPosition.Bottom

        self.__is_default_x_set = True