from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.axisgroup import AxisGroup
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.chartseriescollection import ChartSeriesCollection
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlbarchart import DmlBarChart
    from aspose.words_foss.model.drawing.charts.core.dmlbubblechart import DmlBubbleChart
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.dmldoughnutchart import DmlDoughnutChart
    from aspose.words_foss.model.drawing.charts.core.dmlofpiechart import DmlOfPieChart
    from aspose.words_foss.model.drawing.charts.core.dmlpiechart import DmlPieChart
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    AxisGroup = _lazy_import(globals(), 'AxisGroup', 'aspose.words_foss.model.drawing.charts.axisgroup', 'AxisGroup')
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    ChartSeriesCollection = _lazy_import(globals(), 'ChartSeriesCollection', 'aspose.words_foss.model.drawing.charts.chartseriescollection', 'ChartSeriesCollection')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlBarChart = _lazy_import(globals(), 'DmlBarChart', 'aspose.words_foss.model.drawing.charts.core.dmlbarchart', 'DmlBarChart')
    DmlBubbleChart = _lazy_import(globals(), 'DmlBubbleChart', 'aspose.words_foss.model.drawing.charts.core.dmlbubblechart', 'DmlBubbleChart')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlDoughnutChart = _lazy_import(globals(), 'DmlDoughnutChart', 'aspose.words_foss.model.drawing.charts.core.dmldoughnutchart', 'DmlDoughnutChart')
    DmlOfPieChart = _lazy_import(globals(), 'DmlOfPieChart', 'aspose.words_foss.model.drawing.charts.core.dmlofpiechart', 'DmlOfPieChart')
    DmlPieChart = _lazy_import(globals(), 'DmlPieChart', 'aspose.words_foss.model.drawing.charts.core.dmlpiechart', 'DmlPieChart')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')


class ChartSeriesGroup:
    __chart_ex_auto_gap_width: int = 33
    __setting_unsupported_property_error: str = (
        "The property cannot be set for a series group of this type.")
    __secondary_axes_in_non_combo_chart_error: str = (
        "Only a combo chart, that is, a chart with multiple series groups can have secondary axes.")
    __secondary_axes_for_single_series_group_error: str = (
        "You cannot create secondary axes for a combo chart with a single series group that can have axes.")
    __unsupported_axes_error: str = (
        "Axes are not supported by this type of series group.")

    def __init__(self, dmlChart: DmlChart) -> None:
        self.__dml_chart: DmlChart = dmlChart
        self.__series_collection: ChartSeriesCollection = None

    @property
    def axis_group(self) -> AxisGroup:
        if (not self.__dml_chart.has_axis
                or self.axis_x is self.plot_area.primary_x_axis
                or self.axis_y is self.plot_area.primary_y_axis):
            return AxisGroup.Primary
        return AxisGroup.Secondary

    @axis_group.setter
    def axis_group(self, value: AxisGroup) -> None:
        if self.axis_group == value:
            return

        if not self.__dml_chart.has_axis:
            raise InvalidOperationException(self.__unsupported_axes_error)

        if value == AxisGroup.Primary:
            self.__dml_chart.axis_x = self.plot_area.primary_x_axis
            self.__dml_chart.axis_y = self.plot_area.primary_y_axis
        elif value == AxisGroup.Secondary:
            if len(self.plot_area.charts) <= 1:
                raise InvalidOperationException(self.__secondary_axes_in_non_combo_chart_error)

            if self.get_number_of_series_groups_with_axes() <= 1:
                raise InvalidOperationException(self.__secondary_axes_for_single_series_group_error)

            self.__dml_chart.axis_x = self.plot_area.get_or_create_secondary_x_axis()
            self.__dml_chart.axis_x.set_type(ChartSeriesGroup.get_axis_x_type(self.series_type))
            self.__dml_chart.axis_y = self.plot_area.get_or_create_secondary_y_axis()
        else:
            raise ArgumentOutOfRangeException("value")

    @property
    def axis_x(self) -> ChartAxis:
        return self.__dml_chart.axis_x

    @property
    def axis_y(self) -> ChartAxis:
        return self.__dml_chart.axis_y

    @property
    def bubble_scale(self) -> int:
        bubble_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBubbleChart) else None
        return bubble_chart.bubble_scale if bubble_chart is not None else 0

    @bubble_scale.setter
    def bubble_scale(self, value: int) -> None:
        bubble_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBubbleChart) else None
        if bubble_chart is None:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, 0, 300, "value")

        bubble_chart.bubble_scale = value

    @property
    def dml_chart(self) -> DmlChart:
        return self.__dml_chart

    @property
    def doughnut_hole_size(self) -> int:
        doughnut_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlDoughnutChart) else None
        return doughnut_chart.hole_size if doughnut_chart is not None else 0

    @doughnut_hole_size.setter
    def doughnut_hole_size(self, value: int) -> None:
        doughnut_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlDoughnutChart) else None
        if doughnut_chart is None:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, 0, 90, "value")

        doughnut_chart.hole_size = value

    @property
    def first_slice_angle(self) -> int:
        pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlPieChart) else None
        if pie_chart is None:
            return 0

        chart_type = pie_chart.chart_type
        if chart_type in (DmlChartType.PieChart, DmlChartType.DoughnutChart):
            return pie_chart.first_slice_ang
        if chart_type == DmlChartType.Pie3DChart:
            # MS Word and Word VBA uses this property as a first slice angle in a Pie 3D chart.
            return pie_chart.chart_space.chart_format.view_3_d.rot_y
        return 0

    @first_slice_angle.setter
    def first_slice_angle(self, value: int) -> None:
        pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlPieChart) else None
        if pie_chart is None:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, 0, 360, "value")

        chart_type = pie_chart.chart_type
        if chart_type in (DmlChartType.PieChart, DmlChartType.DoughnutChart):
            pie_chart.first_slice_ang = value
        elif chart_type == DmlChartType.Pie3DChart:
            # MS Word and Word VBA uses this property as a first slice angle in a Pie 3D chart.
            pie_chart.chart_space.chart_format.view_3_d.rot_y = value
        else:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

    @property
    def gap_width(self) -> int:
        if not self.is_gap_width_supported:
            return 0

        bar_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBarChart) else None
        if bar_chart is not None:
            return bar_chart.gap_width

        of_pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlOfPieChart) else None
        if of_pie_chart is not None:
            return of_pie_chart.gap_width

        axis_scaling = self.__dml_chart.axis_x.scaling
        if not axis_scaling.gap_width.is_null_or_auto:
            # Convert to percents.
            return mathutil.double_to_int(axis_scaling.gap_width.value * 100)
        return self.__chart_ex_auto_gap_width

    @gap_width.setter
    def gap_width(self, value: int) -> None:
        if not self.is_gap_width_supported:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, 0, 500, "value")

        bar_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBarChart) else None
        if bar_chart is not None:
            bar_chart.gap_width = value
            return

        of_pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlOfPieChart) else None
        if of_pie_chart is not None:
            of_pie_chart.gap_width = value
            return

        # Convert from percents.
        self.__dml_chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(value / 100)

    @staticmethod
    def get_axis_x_type(seriesType: ChartSeriesType) -> ChartAxisType:
        if seriesType in (
            ChartSeriesType.Area,
            ChartSeriesType.AreaStacked,
            ChartSeriesType.AreaPercentStacked,
            ChartSeriesType.Area3D,
            ChartSeriesType.Area3DStacked,
            ChartSeriesType.Area3DPercentStacked,
            ChartSeriesType.Bar,
            ChartSeriesType.BarStacked,
            ChartSeriesType.BarPercentStacked,
            ChartSeriesType.Bar3D,
            ChartSeriesType.Bar3DStacked,
            ChartSeriesType.Bar3DPercentStacked,
            ChartSeriesType.Column,
            ChartSeriesType.ColumnStacked,
            ChartSeriesType.ColumnPercentStacked,
            ChartSeriesType.Column3D,
            ChartSeriesType.Column3DStacked,
            ChartSeriesType.Column3DPercentStacked,
            ChartSeriesType.Column3DClustered,
            ChartSeriesType.Line,
            ChartSeriesType.LineStacked,
            ChartSeriesType.LinePercentStacked,
            ChartSeriesType.Line3D,
            ChartSeriesType.Radar,
            ChartSeriesType.Stock,
            ChartSeriesType.Surface,
            ChartSeriesType.Surface3D,
            ChartSeriesType.Histogram,
            ChartSeriesType.Pareto,
            ChartSeriesType.ParetoLine,
            ChartSeriesType.BoxAndWhisker,
            ChartSeriesType.Waterfall,
            ChartSeriesType.Funnel,
        ):
            return ChartAxisType.Category
        if seriesType in (
            ChartSeriesType.Bubble,
            ChartSeriesType.Bubble3D,
            ChartSeriesType.Scatter,
        ):
            return ChartAxisType.Value
        if seriesType in (
            ChartSeriesType.Doughnut,
            ChartSeriesType.Pie,
            ChartSeriesType.Pie3D,
            ChartSeriesType.PieOfBar,
            ChartSeriesType.PieOfPie,
            ChartSeriesType.Treemap,
            ChartSeriesType.Sunburst,
            ChartSeriesType.RegionMap,
        ):
            # Series of this types have no axes.
            return ChartAxisType.Category
        raise ArgumentOutOfRangeException()

    def get_number_of_series_groups_with_axes(self) -> int:
        count = 0

        for chart in self.plot_area.charts:
            if chart.has_axis:
                count += 1

        return count

    @property
    def is_gap_width_supported(self) -> bool:
        return self.series_type in (
            ChartSeriesType.Bar,
            ChartSeriesType.BarStacked,
            ChartSeriesType.BarPercentStacked,
            ChartSeriesType.Bar3D,
            ChartSeriesType.Bar3DStacked,
            ChartSeriesType.Bar3DPercentStacked,
            ChartSeriesType.Column,
            ChartSeriesType.ColumnStacked,
            ChartSeriesType.ColumnPercentStacked,
            ChartSeriesType.Column3D,
            ChartSeriesType.Column3DClustered,
            ChartSeriesType.Column3DStacked,
            ChartSeriesType.Column3DPercentStacked,
            ChartSeriesType.PieOfPie,
            ChartSeriesType.PieOfBar,
            ChartSeriesType.Histogram,
            ChartSeriesType.BoxAndWhisker,
            ChartSeriesType.Waterfall,
            ChartSeriesType.Funnel,
        )

    @property
    def overlap(self) -> int:
        bar_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBarChart) else None
        return bar_chart.overlap if bar_chart is not None else 0

    @overlap.setter
    def overlap(self, value: int) -> None:
        bar_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlBarChart) else None
        if bar_chart is None:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, -100, 100, "value")

        bar_chart.overlap = value

    @property
    def plot_area(self) -> DmlChartPlotArea:
        return self.__dml_chart.plot_area

    @property
    def second_section_size(self) -> int:
        pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlOfPieChart) else None
        return pie_chart.second_pie_size if pie_chart is not None else 0

    @second_section_size.setter
    def second_section_size(self, value: int) -> None:
        pie_chart = self.__dml_chart if isinstance(self.__dml_chart, DmlOfPieChart) else None
        if pie_chart is None:
            raise InvalidOperationException(self.__setting_unsupported_property_error)

        argumentutil.check_range_inclusive(value, 5, 200, "value")

        pie_chart.second_pie_size = value

    @property
    def series(self) -> ChartSeriesCollection:
        if self.__series_collection is None:
            self.__series_collection = ChartSeriesCollection(self.__dml_chart)

        return self.__series_collection

    @property
    def series_type(self) -> ChartSeriesType:
        return self.__dml_chart.series_type


from inspect import getattr_static as _static

ChartSeriesGroup.__init__ = _api.keywords(_static(ChartSeriesGroup, '__init__'), False, [['dmlChart']])
