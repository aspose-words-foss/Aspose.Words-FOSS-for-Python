from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlchart_partial_part_1 import DmlChart_partial_part_1
import copy

from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
from aspose.words_foss.model.drawing.charts.core.ichartseriessource import IChartSeriesSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartpr import DmlChartPr
    from aspose.words_foss.model.drawing.charts.core.dmlchartseriescollection import DmlChartSeriesCollection
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
    from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartPr = _lazy_import(globals(), 'DmlChartPr', 'aspose.words_foss.model.drawing.charts.core.dmlchartpr', 'DmlChartPr')
    DmlChartSeriesCollection = _lazy_import(globals(), 'DmlChartSeriesCollection', 'aspose.words_foss.model.drawing.charts.core.dmlchartseriescollection', 'DmlChartSeriesCollection')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')
    IDmlChart3D = _lazy_import(globals(), 'IDmlChart3D', 'aspose.words_foss.model.drawing.charts.core.idmlchart3d', 'IDmlChart3D')


class DmlChart(DmlChart_partial_part_1, IChartSeriesSource):
    __unknown_series_type: ChartSeriesType = ChartSeriesType(-1)

    def __init__(self) -> None:
        self.__non_empty_series: list["ChartSeries"] = None
        self.__series: DmlChartSeriesCollection = None
        self.__first_series: "ChartSeries" = None
        self.__chart_pr: DmlChartPr = None
        self.__document: DocumentBase = None
        self.__ax_id_index: int = 0
        self.__plot_area: "DmlChartPlotArea" = None
        self.__max_points_count: int = -1
        self.__axis_x: ChartAxis = None
        self.__axis_y: ChartAxis = None
        self.__axis_z: ChartAxis = None
        self.__series_type: ChartSeriesType = self.__unknown_series_type

    @property
    def axis_x(self) -> ChartAxis:
        if self.__axis_x is None and self.has_axis:
            chart_2d = self if isinstance(self, IDmlChart2D) else None
            if chart_2d is not None:
                self.__axis_x = chart_2d.ax_x
        return self.__axis_x

    @axis_x.setter
    def axis_x(self, value: ChartAxis) -> None:
        # Cannot remove axis from a DML chart.
        self.chart_pr.set_property(DmlChartAttrs.AxIdX, value.ax_id)
        self.__axis_x = value

    @property
    def axis_y(self) -> ChartAxis:
        if self.__axis_y is None and self.has_axis:
            chart_2d = self if isinstance(self, IDmlChart2D) else None
            if chart_2d is not None:
                self.__axis_y = chart_2d.ax_y
        return self.__axis_y

    @axis_y.setter
    def axis_y(self, value: ChartAxis) -> None:
        # Cannot remove axis from a DML chart.
        self.chart_pr.set_property(DmlChartAttrs.AxIdY, value.ax_id)
        self.__axis_y = value

    @property
    def axis_z(self) -> ChartAxis:
        if self.__axis_z is None and self.has_axis:
            chart_3d = self if isinstance(self, IDmlChart3D) else None
            if chart_3d is not None:
                self.__axis_z = chart_3d.ax_z
        return self.__axis_z

    @property
    def chart_pr(self) -> DmlChartPr:
        if self.__chart_pr is None:
            self.__chart_pr = DmlChartPr(self.document)
        return self.__chart_pr

    @chart_pr.setter
    def chart_pr(self, value: DmlChartPr) -> None:
        self.__chart_pr = value

    @property
    def chart_space(self) -> DmlChartSpace:
        return self.__plot_area.parent_chart_format.dml_chart_space

    @property
    def chart_type(self) -> DmlChartType:
        raise NotImplementedError

    def clone(self) -> "DmlChart":
        lhs = copy.copy(self)

        lhs.__plot_area = None
        lhs.__non_empty_series = None

        if self.__chart_pr is not None:
            lhs.chart_pr = self.__chart_pr.clone()

        lhs.__series = DmlChartSeriesCollection(lhs)
        for series in lhs.series.series_list:
            series.set_chart(lhs)

        labels = lhs.chart_pr.get_direct_property(DmlChartAttrs.DLbls)
        if labels is not None:
            labels.set_chart(lhs, None)

        lhs.__axis_x = None
        lhs.__axis_y = None
        lhs.__axis_z = None

        return lhs

    @property
    def data_labels(self) -> "ChartDataLabelCollection":
        from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection

        data_labels = self.chart_pr.get_property(DmlChartAttrs.DLbls)
        return data_labels if data_labels is not None else ChartDataLabelCollection(self, None)

    @property
    def default_series_type(self) -> ChartSeriesType:
        raise NotImplementedError

    @property
    def destination_chart(self) -> "DmlChart":
        return self

    @property
    def document(self) -> DocumentBase:
        if self.__document is None:
            self.__document = (
                None
                if (self.__plot_area is None or self.chart_space is None)
                else self.chart_space.dml.document
            )
        return self.__document

    @document.setter
    def document(self, value: DocumentBase) -> None:
        self.__document = value

    @property
    def first_series(self) -> "ChartSeries":
        if self.__first_series is None:
            series_list = self.non_empty_series
            self.__first_series = None if len(series_list) == 0 else series_list[0]

            # WORDSNET-23643 Use the first series containing x and y values.
            for series in series_list:
                if not series.x.is_empty:
                    self.__first_series = series
                    break

        return self.__first_series

    def get_series_index(self, index: int) -> int:
        return (len(self.non_empty_series) - index - 1) if self.is_z_axis_with_reverse_order else index

    @property
    def has_axis(self) -> bool:
        chart_type = self.chart_type
        if chart_type in (
            DmlChartType.AreaChart,
            DmlChartType.Area3DChart,
            DmlChartType.LineChart,
            DmlChartType.Line3DChart,
            DmlChartType.StockChart,
            DmlChartType.RadarChart,
            DmlChartType.ScatterChart,
            DmlChartType.BarChart,
            DmlChartType.Bar3DChart,
            DmlChartType.SurfaceChart,
            DmlChartType.Surface3DChart,
            DmlChartType.BubbleChart,
        ):
            return True
        if chart_type == DmlChartType.ChartExChart:
            if self.series_type in (
                ChartSeriesType.Sunburst,
                ChartSeriesType.Treemap,
                ChartSeriesType.RegionMap,
            ):
                return False
            return True
        # PieChart, Pie3DChart, DoughnutChart, OfPieChart and default
        return False

    @property
    def is_3_d(self) -> bool:
        return self.chart_type in (
            DmlChartType.Pie3DChart,
            DmlChartType.Area3DChart,
            DmlChartType.Line3DChart,
            DmlChartType.Bar3DChart,
            DmlChartType.Surface3DChart,
            DmlChartType.SurfaceChart,
        )

    @property
    def is_z_axis_with_reverse_order(self) -> bool:
        axis_z = self.axis_z
        return self.is_3_d and axis_z is not None and axis_z.reverse_order

    @property
    def non_empty_series(self) -> list["ChartSeries"]:
        if self.__non_empty_series is None:
            self.__non_empty_series = []
            for series in self.series.series_list:
                if series.has_points:
                    self.__non_empty_series.append(series)

        return self.__non_empty_series

    @property
    def plot_area(self) -> "DmlChartPlotArea":
        return self.__plot_area

    @property
    def render_legend_for_data_points(self) -> bool:
        return (self.series.count == 1
                and self.first_series is not None
                and (self.first_series.data_points.has_custom_data_points or self.vary_colors)
                and self.series_type != ChartSeriesType.Waterfall)

    def reset_non_emtpy_series(self) -> None:
        self.__non_empty_series = None
        self.__first_series = None

    @property
    def series(self) -> DmlChartSeriesCollection:
        if self.__series is None:
            self.__series = DmlChartSeriesCollection(self)

        return self.__series

    @property
    def series_list(self) -> list["ChartSeries"]:
        return self.series.series_list

    @property
    def series_type(self) -> ChartSeriesType:
        if self.__series_type == self.__unknown_series_type:
            return self.default_series_type

        return self.__series_type

    def set_plot_area(self, plotArea: "DmlChartPlotArea") -> None:
        self.__plot_area = plotArea

    def update_series_type(self) -> None:
        if (self.__series_type != self.__unknown_series_type) or (self.__series is None) or (self.__series.count == 0):
            return

        self.__series_type = self.__series[0].series_type

        # A pareto line is a special series in a pareto chart.
        if self.__series_type == ChartSeriesType.ParetoLine:
            self.__series_type = ChartSeriesType.Pareto

    @property
    def vary_colors(self) -> bool:
        return self.chart_pr.get_property(DmlChartAttrs.VaryColors)

    @vary_colors.setter
    def vary_colors(self, value: bool) -> None:
        self.chart_pr.set_property(DmlChartAttrs.VaryColors, value)

    def warn(self, warningType: WarningType, message: str) -> None:
        if self.__plot_area is not None:
            self.__plot_area.warn(warningType, message)