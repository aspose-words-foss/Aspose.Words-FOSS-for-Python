from __future__ import annotations
from typing import Iterator, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts.axisgroup import AxisGroup
    from aspose.words_foss.model.drawing.charts.chartseriesgroup import ChartSeriesGroup
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
    from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.rw.factories import readerfactory
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    AxisGroup = _lazy_import(globals(), 'AxisGroup', 'aspose.words_foss.model.drawing.charts.axisgroup', 'AxisGroup')
    ChartSeriesGroup = _lazy_import(globals(), 'ChartSeriesGroup', 'aspose.words_foss.model.drawing.charts.chartseriesgroup', 'ChartSeriesGroup')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChart = _lazy_import(globals(), 'DmlChart', 'aspose.words_foss.model.drawing.charts.core.dmlchart', 'DmlChart')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    readerfactory = _lazy_import(globals(), 'readerfactory', 'aspose.words_foss.rw.factories', 'readerfactory')


class ChartSeriesGroupCollection:
    __required_at_least_one_series_group_error: str = "There must be at least one series group in a chart."
    __cannot_add_series_groups_error: str = "You cannot add series groups to charts of this type."
    __cannot_add_series_groups_of_this_type_error: str = "You cannot add series groups of this type."

    def __init__(self, chartSpace: DmlChartSpace) -> None:
        self.__chart_space: DmlChartSpace = chartSpace
        self.__series_groups: list[ChartSeriesGroup] = []
        self.fill_series_groups()

    @overload
    def add(self, seriesType: ChartSeriesType, /) -> ChartSeriesGroup: ...
    @overload
    def add(self, dmlChart: DmlChart, /) -> ChartSeriesGroup: ...
    def add(self, seriesType: ChartSeriesType | DmlChart, /) -> ChartSeriesGroup:
        if isinstance(seriesType, DmlChart):
            series_group = ChartSeriesGroup(seriesType)
            self.__series_groups.append(series_group)
            return series_group

        # It is expected that a chart contains at least one series group.

        # Throw only if the current chart is not already a combo chart.
        if self.__chart_space.is_chart_ex or (
            self.count == 1 and not self.is_allowed_in_combo_charts(self[0].series_type)
        ):
            raise InvalidOperationException(self.__cannot_add_series_groups_error)

        if not self.is_allowed_in_combo_charts(seriesType):
            raise InvalidOperationException(self.__cannot_add_series_groups_of_this_type_error)

        dml_chart = self.create_dml_chart(seriesType)
        self.__chart_space.charts.append(dml_chart)

        return self.add(dml_chart)

    @property
    def count(self) -> int:
        return len(self.__series_groups)

    def create_dml_chart(self, seriesType: ChartSeriesType) -> DmlChart:
        chart_type = dmlchartutil.series_type_to_chart_type(seriesType)
        doc = self.__chart_space.chart_format.document
        chart_inserter = readerfactory.create_chart_inserter()

        tmp_chart_space = chart_inserter.create_chart_space(chart_type, doc)
        new_dml_chart = tmp_chart_space.first_chart
        new_dml_chart.series.clear()

        if new_dml_chart.has_axis:
            self.define_axes_for_new_dml_chart(new_dml_chart)

        new_dml_chart.set_plot_area(self.__chart_space.chart_format.plot_area)

        return new_dml_chart

    def define_axes_for_new_dml_chart(self, dmlChart: DmlChart) -> None:
        plot_area = self.__chart_space.chart_format.plot_area

        chart_2d = dmlChart if isinstance(dmlChart, IDmlChart2D) else None
        if chart_2d is not None and chart_2d.ax_x is not None:

            primary_x_axis = plot_area.primary_x_axis
            primary_y_axis = plot_area.primary_y_axis

            axis_group = self.get_new_dml_chart_axis_group(dmlChart)
            axis_x = primary_x_axis if axis_group == AxisGroup.Primary else plot_area.secondary_x_axis
            axis_y = primary_y_axis if axis_group == AxisGroup.Primary else plot_area.secondary_y_axis

            if axis_x is None:
                plot_area.axes.append(chart_2d.ax_x)
                plot_area.axes.append(chart_2d.ax_y)

                if primary_x_axis is not None:
                    dmlchartutil.set_x_axis_opposite_position(chart_2d.ax_x, primary_x_axis.actual_axis_position)
                    dmlchartutil.set_y_axis_opposite_position(chart_2d.ax_y, primary_y_axis.actual_axis_position)
            else:
                dmlChart.axis_x = axis_x
                chart_2d.ax_x = axis_x
                dmlChart.axis_y = axis_y
                chart_2d.ax_y = axis_y

        # Combo charts do not support 3D chart series groups.

    def fill_series_groups(self) -> None:
        for dml_chart in self.__chart_space.charts:
            self.add(dml_chart)

    def get_enumerator(self) -> Iterator[ChartSeriesGroup]:
        return iter(self.__series_groups)

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_new_dml_chart_axis_group(self, dmlChart: DmlChart) -> AxisGroup:
        if self.count == 0:
            return AxisGroup.Primary

        # Assign numeric X chart series to a separate axis group than category X chart series like MS Word does.
        # Otherwise category values would refer to 1, 2, 3... numbers.
        if self.is_numeric_x(self[0].series_type) == self.is_numeric_x(dmlChart.series_type):
            return self[0].axis_group
        else:
            return AxisGroup.Secondary if self[0].axis_group == AxisGroup.Primary else AxisGroup.Primary

    @staticmethod
    def is_allowed_in_combo_charts(seriesType: ChartSeriesType) -> bool:
        return seriesType in (
            ChartSeriesType.Area,
            ChartSeriesType.AreaStacked,
            ChartSeriesType.AreaPercentStacked,
            ChartSeriesType.Bar,
            ChartSeriesType.BarStacked,
            ChartSeriesType.BarPercentStacked,
            ChartSeriesType.Column,
            ChartSeriesType.ColumnStacked,
            ChartSeriesType.ColumnPercentStacked,
            ChartSeriesType.Doughnut,
            ChartSeriesType.Line,
            ChartSeriesType.LineStacked,
            ChartSeriesType.LinePercentStacked,
            ChartSeriesType.Pie,
            ChartSeriesType.PieOfBar,
            ChartSeriesType.PieOfPie,
            ChartSeriesType.Radar,
            ChartSeriesType.Scatter,
            ChartSeriesType.Stock,
        )

    @staticmethod
    def is_numeric_x(seriesType: ChartSeriesType) -> bool:
        return seriesType in (
            ChartSeriesType.Scatter,
            ChartSeriesType.Bubble,
            ChartSeriesType.Bubble3D,
            ChartSeriesType.Histogram,
        )

    def remove_at(self, index: int) -> None:
        argumentutil.check_range_inclusive(index, 0, self.count - 1, "index")

        # Let's do not remove all series groups so that adding series using the Chart.Series property will work
        # without errors. (When using the property, new series are added to the first DmlChart/SeriesGroup.)
        if self.count == 1:
            raise InvalidOperationException(self.__required_at_least_one_series_group_error)

        self.__chart_space.charts.pop(index)

        self.__series_groups.pop(index)

    def __getitem__(self, index: int) -> ChartSeriesGroup:
        if not 0 <= index < len(self.__series_groups):
            raise ArgumentOutOfRangeException("index")
        return self.__series_groups[index]


from inspect import getattr_static as _static

ChartSeriesGroupCollection.__init__ = _api.keywords(_static(ChartSeriesGroupCollection, '__init__'), False, [['chartSpace']])
ChartSeriesGroupCollection.add = _api.keywords(_static(ChartSeriesGroupCollection, 'add'), False, [['seriesType'], ['dmlChart']])
