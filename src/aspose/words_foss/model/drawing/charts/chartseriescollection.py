from __future__ import annotations
from typing import Any

from aspose.words_foss.model.drawing.charts.chartseriescollection_partial_part_1 import ChartSeriesCollection_partial_part_1
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.ichartseriessource import IChartSeriesSource
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.axisscaling import AxisScaling
    from aspose.words_foss.model.drawing.charts.axisbound import AxisBound
    from aspose.words_foss.model.drawing.charts.axisbuiltinunit import AxisBuiltInUnit
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.chartdatapointcollection import ChartDataPointCollection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
else:
    ChartSeries = _lazy_import(globals(), 'ChartSeries', 'aspose.words_foss.model.drawing.charts.chartseries', 'ChartSeries')
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    AxisScaling = _lazy_import(globals(), 'AxisScaling', 'aspose.words_foss.model.drawing.charts.axisscaling', 'AxisScaling')
    AxisBound = _lazy_import(globals(), 'AxisBound', 'aspose.words_foss.model.drawing.charts.axisbound', 'AxisBound')
    AxisBuiltInUnit = _lazy_import(globals(), 'AxisBuiltInUnit', 'aspose.words_foss.model.drawing.charts.axisbuiltinunit', 'AxisBuiltInUnit')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ChartDataPointCollection = _lazy_import(globals(), 'ChartDataPointCollection', 'aspose.words_foss.model.drawing.charts.chartdatapointcollection', 'ChartDataPointCollection')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')


class ChartSeriesCollection(ChartSeriesCollection_partial_part_1):
    def __init__(self, chartSeriesSource: IChartSeriesSource) -> None:
        self.__chart_series_source: IChartSeriesSource = chartSeriesSource

    @staticmethod
    def add_pareto_line_series(dmlChart: DmlChart, ownerSeries: ChartSeries) -> None:
        paretoLine = ChartSeries(dmlChart)
        paretoLine.layout_type = SeriesLayout.ParetoLine
        paretoLine.owner = ownerSeries
        dmlChart.plot_area.add_series(paretoLine)

        paretoLineAxis = dmlChart.plot_area.get_or_create_secondary_y_axis()
        scaling = AxisScaling()
        scaling.minimum = AxisBound(0)
        scaling.maximum = AxisBound(1)
        paretoLineAxis.chart_axis_pr.set_property(DmlChartAxisAttrs.Scaling, scaling)
        paretoLineAxis.display_unit.unit = AxisBuiltInUnit.Percentage
        paretoLineAxis.has_major_gridlines = False

        paretoLine.axis_id = paretoLineAxis.ax_id

    def clear(self) -> None:
        self.__chart_series_source.clear()

    def remove_at(self, index: int) -> None:
        self.__chart_series_source.remove_at(index)

    @staticmethod
    def set_marker_defaults(series: ChartSeries, markerStyle: Any) -> None:
        marker = ChartMarker(series.chart)
        marker.marker_pr.set_property(DmlChartMarkerAttr.Symbol, markerStyle)
        series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.Marker, marker)

    @staticmethod
    def set_pie_chart_sp_pr_defaults(series: ChartSeries) -> None:
        spPr = DmlChartSpPr()
        spPr.outline = DmlOutline()
        schemeColor = DmlSchemeColor(ThemeColor.Light1)
        spPr.outline.fill = DmlSolidFill(schemeColor)
        spPr.outline.width_in_emus = 19050
        series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.SpPr, spPr)

    @staticmethod
    def set_scatter_sp_pr_defaults(series: ChartSeries) -> None:
        spPr = DmlChartSpPr()
        spPr.outline = DmlOutline()
        spPr.outline.fill = DmlNoFill()
        spPr.outline.end_cap = EndCap.Round
        spPr.outline.width_in_emus = 19050
        series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.SpPr, spPr)

    @staticmethod
    def set_series_typed_properties(series: ChartSeries) -> None:
        # This is required because if SpPr is not set explicitly, the default properties are returned.
        # If customer changes properties, all series with default properties are changed, that is incorrect,
        # only concrete series must be changed.
        series.default_data_point.point_pr.set_property(DmlChartDataPointAttr.SpPr, DmlChartSpPr())

        # MS Word initializes invertIfNegative to false by default. And the property has this value in created
        # charts. Let's do the same.
        if ChartDataPointCollection.supports_invert_if_negative(series.chart.chart_type):
            series.invert_if_negative = False

        chartType = series.chart.chart_type
        if chartType in (DmlChartType.LineChart, DmlChartType.RadarChart):
            ChartSeriesCollection.set_marker_defaults(series, MarkerSymbol.None_)
        elif chartType == DmlChartType.StockChart:
            ChartSeriesCollection.set_marker_defaults(series, MarkerSymbol.None_)
            ChartSeriesCollection.set_scatter_sp_pr_defaults(series)
        elif chartType == DmlChartType.ScatterChart:
            ChartSeriesCollection.set_marker_defaults(series, MarkerSymbol.Circle)
            ChartSeriesCollection.set_scatter_sp_pr_defaults(series)
        elif chartType in (
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
            DmlChartType.DoughnutChart,
        ):
            ChartSeriesCollection.set_pie_chart_sp_pr_defaults(series)
        else:
            pass


from inspect import getattr_static as _static

ChartSeriesCollection.__init__ = _api.keywords(_static(ChartSeriesCollection, '__init__'), False, [['chartSeriesSource']])
