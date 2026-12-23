from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlarea3dchart import DmlArea3DChart
    from aspose.words_foss.model.drawing.charts.core.dmlareachart import DmlAreaChart
    from aspose.words_foss.model.drawing.charts.core.dmlbar3dchart import DmlBar3DChart
    from aspose.words_foss.model.drawing.charts.core.dmlbarchart import DmlBarChart
    from aspose.words_foss.model.drawing.charts.core.dmlbubblechart import DmlBubbleChart
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.dmldoughnutchart import DmlDoughnutChart
    from aspose.words_foss.model.drawing.charts.core.dmlline3dchart import DmlLine3DChart
    from aspose.words_foss.model.drawing.charts.core.dmllinechart import DmlLineChart
    from aspose.words_foss.model.drawing.charts.core.dmlofpiechart import DmlOfPieChart
    from aspose.words_foss.model.drawing.charts.core.dmlpie3dchart import DmlPie3DChart
    from aspose.words_foss.model.drawing.charts.core.dmlpiechart import DmlPieChart
    from aspose.words_foss.model.drawing.charts.core.dmlradarchart import DmlRadarChart
    from aspose.words_foss.model.drawing.charts.core.dmlscatterchart import DmlScatterChart
    from aspose.words_foss.model.drawing.charts.core.dmlstockchart import DmlStockChart
    from aspose.words_foss.model.drawing.charts.core.dmlsurface3dchart import DmlSurface3DChart
    from aspose.words_foss.model.drawing.charts.core.dmlsurfacechart import DmlSurfaceChart
    from dotnet.exceptions import ArgumentException
else:
    DmlArea3DChart = _lazy_import(globals(), 'DmlArea3DChart', 'aspose.words_foss.model.drawing.charts.core.dmlarea3dchart', 'DmlArea3DChart')
    DmlAreaChart = _lazy_import(globals(), 'DmlAreaChart', 'aspose.words_foss.model.drawing.charts.core.dmlareachart', 'DmlAreaChart')
    DmlBar3DChart = _lazy_import(globals(), 'DmlBar3DChart', 'aspose.words_foss.model.drawing.charts.core.dmlbar3dchart', 'DmlBar3DChart')
    DmlBarChart = _lazy_import(globals(), 'DmlBarChart', 'aspose.words_foss.model.drawing.charts.core.dmlbarchart', 'DmlBarChart')
    DmlBubbleChart = _lazy_import(globals(), 'DmlBubbleChart', 'aspose.words_foss.model.drawing.charts.core.dmlbubblechart', 'DmlBubbleChart')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlDoughnutChart = _lazy_import(globals(), 'DmlDoughnutChart', 'aspose.words_foss.model.drawing.charts.core.dmldoughnutchart', 'DmlDoughnutChart')
    DmlLine3DChart = _lazy_import(globals(), 'DmlLine3DChart', 'aspose.words_foss.model.drawing.charts.core.dmlline3dchart', 'DmlLine3DChart')
    DmlLineChart = _lazy_import(globals(), 'DmlLineChart', 'aspose.words_foss.model.drawing.charts.core.dmllinechart', 'DmlLineChart')
    DmlOfPieChart = _lazy_import(globals(), 'DmlOfPieChart', 'aspose.words_foss.model.drawing.charts.core.dmlofpiechart', 'DmlOfPieChart')
    DmlPie3DChart = _lazy_import(globals(), 'DmlPie3DChart', 'aspose.words_foss.model.drawing.charts.core.dmlpie3dchart', 'DmlPie3DChart')
    DmlPieChart = _lazy_import(globals(), 'DmlPieChart', 'aspose.words_foss.model.drawing.charts.core.dmlpiechart', 'DmlPieChart')
    DmlRadarChart = _lazy_import(globals(), 'DmlRadarChart', 'aspose.words_foss.model.drawing.charts.core.dmlradarchart', 'DmlRadarChart')
    DmlScatterChart = _lazy_import(globals(), 'DmlScatterChart', 'aspose.words_foss.model.drawing.charts.core.dmlscatterchart', 'DmlScatterChart')
    DmlStockChart = _lazy_import(globals(), 'DmlStockChart', 'aspose.words_foss.model.drawing.charts.core.dmlstockchart', 'DmlStockChart')
    DmlSurface3DChart = _lazy_import(globals(), 'DmlSurface3DChart', 'aspose.words_foss.model.drawing.charts.core.dmlsurface3dchart', 'DmlSurface3DChart')
    DmlSurfaceChart = _lazy_import(globals(), 'DmlSurfaceChart', 'aspose.words_foss.model.drawing.charts.core.dmlsurfacechart', 'DmlSurfaceChart')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def create_chart(chartType: DmlChartType) -> DmlChart:
    if chartType == DmlChartType.AreaChart:
        return DmlAreaChart()
    if chartType == DmlChartType.Area3DChart:
        return DmlArea3DChart()
    if chartType == DmlChartType.LineChart:
        return DmlLineChart()
    if chartType == DmlChartType.Line3DChart:
        return DmlLine3DChart()
    if chartType == DmlChartType.StockChart:
        return DmlStockChart()
    if chartType == DmlChartType.RadarChart:
        return DmlRadarChart()
    if chartType == DmlChartType.ScatterChart:
        return DmlScatterChart()
    if chartType == DmlChartType.PieChart:
        return DmlPieChart()
    if chartType == DmlChartType.Pie3DChart:
        return DmlPie3DChart()
    if chartType == DmlChartType.DoughnutChart:
        return DmlDoughnutChart()
    if chartType == DmlChartType.BarChart:
        return DmlBarChart()
    if chartType == DmlChartType.Bar3DChart:
        return DmlBar3DChart()
    if chartType == DmlChartType.OfPieChart:
        return DmlOfPieChart()
    if chartType == DmlChartType.SurfaceChart:
        return DmlSurfaceChart()
    if chartType == DmlChartType.Surface3DChart:
        return DmlSurface3DChart()
    if chartType == DmlChartType.BubbleChart:
        return DmlBubbleChart()
    raise ArgumentException("Unexpected chart type.")