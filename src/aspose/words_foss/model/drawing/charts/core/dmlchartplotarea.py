from __future__ import annotations

import copy
from functools import cmp_to_key
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea_partial_part_1 import DmlChartPlotArea_partial_part_1
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from dotnet.collections import IComparer
from aspose.words_foss.model.drawing.charts.core.ichartseriessource import IChartSeriesSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget import LayoutTarget
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    LayoutTarget = _lazy_import(globals(), 'LayoutTarget', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget', 'LayoutTarget')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartdatatable import ChartDataTable
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsurface import DmlChartSurface
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.document.warningtype import WarningType


class DmlChartPlotArea(DmlChartPlotArea_partial_part_1, DmlExtensionListSource, IChartSeriesSource):
    def __init__(self, chartFormat: DmlChartFormat) -> None:
        super().__init__()
        self.__charts: list[DmlChart] = []
        self.__non_empty_charts: list[DmlChart] = None
        self.__axes_map: IntToObjDictionary[ChartAxis] = IntToObjDictionary()
        self.__axes: list[ChartAxis] = []
        self.__data_table: 'ChartDataTable' = None
        self.__layout: DmlChartManualLayout = None
        self.__sp_pr: DmlChartSpPr = None
        self.__parent_chart_format: DmlChartFormat = chartFormat
        self.__surface: DmlChartSurface = None
        self.__region_extensions: StringToObjDictionary[DmlExtension] = None
        self.__series_list: list[ChartSeries] = None
        self.__last_axis_id: int = 0

    def add_axis(self, axis: ChartAxis) -> None:
        axis.plot_area = self
        self.__axes.append(axis)
        self.__axes_map[axis.ax_id] = axis

    def add_chart(self, chart: DmlChart) -> None:
        chart.set_plot_area(self)
        self.__charts.append(chart)

    def add_series(self, series: ChartSeries) -> None:
        # Series are displayed by the order of the charts and of the series in each chart;
        # in the list opened by 'Change Chart Series Type' they are ordered by Order.
        series.index = self.get_max_series_index() + 1
        series.order = self.get_max_series_order() + 1

        if self.__series_list is not None:
            self.__series_list.append(series)

        series.chart.series.add(series)

    @property
    def charts(self) -> list[DmlChart]:
        return self.__charts

    def clear(self) -> None:
        if self.__series_list is not None:
            self.__series_list.clear()

        chart_space = self.__parent_chart_format.dml_chart_space
        if chart_space.is_chart_ex:
            chart_space.data.clear()

        for chart in self.charts:
            chart.series.clear()

            # Need to clear the X axis date flag otherwise the axis type may not match inserted data.
            chart.set_x_axis_date_category_attribute(False)

    def clear_axes(self) -> None:
        self.__axes.clear()
        self.__axes_map.clear()

    def clone(self) -> DmlChartPlotArea:
        lhs = copy.copy(self)

        if self.__data_table is not None:
            lhs.__data_table = self.__data_table.clone()

        if self.__layout is not None:
            lhs.__layout = self.__layout.clone()

        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__charts is not None:
            chart_list: list[DmlChart] = []
            for chart in self.__charts:
                cloned = chart.clone()
                cloned.set_plot_area(lhs)
                chart_list.append(cloned)
                lhs.__charts = chart_list

        if self.__surface is not None:
            lhs.__surface = self.__surface.clone()

        lhs.__region_extensions = self.clone_extensions(self.__region_extensions)

        lhs.__axes = []
        lhs.__axes_map = IntToObjDictionary()
        for axis in self.__axes:
            cloned_axis = axis.clone()
            lhs.add_axis(cloned_axis)
            chart_index = self.__charts.index(axis.chart) if axis.chart in self.__charts else -1
            cloned_axis.set_chart(None if chart_index < 0 else lhs.__charts[chart_index])

        lhs.extensions = self.clone_extensions()

        lhs.__series_list = None

        return lhs

    @property
    def data_table(self) -> ChartDataTable:
        return self.__data_table

    @data_table.setter
    def data_table(self, value: ChartDataTable) -> None:
        self.__data_table = value

    @property
    def destination_chart(self) -> DmlChart:
        return self.first_chart

    @property
    def first_chart(self) -> DmlChart:
        if len(self.charts) > 0:
            return self.charts[0]

        return None

    def get_axis(self, axId: int) -> ChartAxis:
        return self.__axes_map[axId]

    def get_cross_axis(self, axId: int, supposedCrossAxIdX: int) -> ChartAxis:
        # Get supposed cross axis and check whether it actually crosses the specified axis.
        cross_ax = self.get_axis(supposedCrossAxIdX)
        if cross_ax is None or cross_ax.cross_ax == axId:
            return cross_ax

        for axis in self.__axes:
            if axis.cross_ax == axId:
                return axis

        return cross_ax

    def get_height_factor_3_d(self, chart: DmlChart, heightFactor: float, factor: float) -> float:
        if self.__parent_chart_format.view_3_d.rot_x != 0:
            if chart.series.count == 1:
                factor = 0.67 if heightFactor < 0.85 else 0.49
            else:
                factor = 0.86 if heightFactor < 0.84 else 0.55

        return factor

    @staticmethod
    def get_height_factor_area_3_d_chart(chart: DmlChart, heightFactor: float) -> float:
        if chart.series.count == 1:
            factor = 0.67 if heightFactor < 0.85 else 0.45
        else:
            factor = 0.85 if heightFactor < 0.83 else 0.55

        return factor

    def get_max_series_index(self) -> int:
        max_index = -1

        for chart in self.charts:
            for series in chart.series:
                if max_index < series.index:
                    max_index = series.index

        return max_index

    def get_max_series_order(self) -> int:
        max_order = -1

        for chart in self.charts:
            for series in chart.series:
                if max_order < series.order:
                    max_order = series.order

        return max_order

    @property
    def has_axis(self) -> bool:
        return len(self.__axes) > 0

    def has_series_of_x_axis(self, axisX: ChartAxis) -> bool:
        for chart in self.charts:
            if chart.has_axis and (chart.axis_x is axisX) and (chart.series.count > 0):
                return True

        return False

    @property
    def is_inner(self) -> bool:
        return (self.layout is not None) and (self.layout.layout_target == LayoutTarget.Inner)

    @property
    def layout(self) -> DmlChartManualLayout:
        return self.__layout

    @layout.setter
    def layout(self, value: DmlChartManualLayout) -> None:
        self.__layout = value

    @staticmethod
    def link_axes(xAxis: ChartAxis, yAxis: ChartAxis) -> None:
        xAxis.cross_ax = yAxis.ax_id
        xAxis.cross_axis = yAxis
        yAxis.cross_ax = xAxis.ax_id
        yAxis.cross_axis = xAxis

    @property
    def non_empty_charts(self) -> list[DmlChart]:
        if self.__non_empty_charts is None:
            self.__non_empty_charts = []
            for chart in self.charts:
                if not chart.is_empty:
                    self.__non_empty_charts.append(chart)

        return self.__non_empty_charts

    @property
    def parent_chart_format(self) -> DmlChartFormat:
        return self.__parent_chart_format

    @property
    def region_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__region_extensions

    @region_extensions.setter
    def region_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__region_extensions = value

    def remove_at(self, index: int) -> None:
        series_list = self.series_list
        if not (0 <= index < len(series_list)):
            raise ArgumentOutOfRangeException()

        series = series_list[index]
        self.__series_list.pop(index)
        series.chart.series.remove(series)

    def remove_axis(self, axisId: int) -> None:
        axis = self.__axes_map[axisId]
        if axis is None:
            return

        self.__axes_map.remove(axisId)
        if axis in self.__axes:
            self.__axes.remove(axis)

    def remove_series(self, series: ChartSeries) -> None:
        if self.__series_list is not None and series in self.__series_list:
            self.__series_list.remove(series)

    @property
    def render_legend_for_data_points(self) -> bool:
        # Legend is rendered for each data point if there is only one chart and
        # "RenderLegendForDataPoints" property of the first series is true.
        if len(self.charts) == 1:
            return self.first_chart.render_legend_for_data_points

        return False

    @property
    def series_list(self) -> list[ChartSeries]:
        if self.__series_list is None:
            self.__series_list = []
            for chart in self.__charts:
                self.__series_list.extend(chart.series)

            self.__series_list.sort(
                key=cmp_to_key(DmlChartPlotArea.ChartSeriesComparerByIndex().compare))

        return self.__series_list

    def set_chart_format(self, chartFormat: DmlChartFormat) -> None:
        self.__parent_chart_format = chartFormat
        if self.__data_table is not None:
            self.__data_table.set_plot_area(chartFormat.plot_area)

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def surface(self) -> DmlChartSurface:
        return self.__surface

    @surface.setter
    def surface(self, value: DmlChartSurface) -> None:
        self.__surface = value

    def warn(self, warningType: WarningType, message: str) -> None:
        self.__parent_chart_format.warn(warningType, message)

    class ChartSeriesComparerByIndex(IComparer):
        def compare(self, series1: ChartSeries, series2: ChartSeries) -> int:
            return series1.index - series2.index