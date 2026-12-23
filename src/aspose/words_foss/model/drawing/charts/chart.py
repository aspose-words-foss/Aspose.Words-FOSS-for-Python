from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxiscollection import ChartAxisCollection
    from aspose.words_foss.model.drawing.charts.chartdatatable import ChartDataTable
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartseriescollection import ChartSeriesCollection
    from aspose.words_foss.model.drawing.charts.chartseriesgroupcollection import ChartSeriesGroupCollection
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.charts.core import chartstyleresolver
    from aspose.words_foss.model.drawing.charts.charttitle import ChartTitle
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    ChartAxisCollection = _lazy_import(globals(), 'ChartAxisCollection', 'aspose.words_foss.model.drawing.charts.chartaxiscollection', 'ChartAxisCollection')
    ChartDataTable = _lazy_import(globals(), 'ChartDataTable', 'aspose.words_foss.model.drawing.charts.chartdatatable', 'ChartDataTable')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    ChartSeriesCollection = _lazy_import(globals(), 'ChartSeriesCollection', 'aspose.words_foss.model.drawing.charts.chartseriescollection', 'ChartSeriesCollection')
    ChartSeriesGroupCollection = _lazy_import(globals(), 'ChartSeriesGroupCollection', 'aspose.words_foss.model.drawing.charts.chartseriesgroupcollection', 'ChartSeriesGroupCollection')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')
    chartstyleresolver = _lazy_import(globals(), 'chartstyleresolver', 'aspose.words_foss.model.drawing.charts.core', 'chartstyleresolver')
    ChartTitle = _lazy_import(globals(), 'ChartTitle', 'aspose.words_foss.model.drawing.charts.charttitle', 'ChartTitle')


class Chart(IChartFormatSource):
    def __init__(self, dmlChartSpace: DmlChartSpace) -> None:
        self.__series_collection: ChartSeriesCollection = None
        self.__chart_space: DmlChartSpace = dmlChartSpace
        self.__axes: ChartAxisCollection = None
        self.__title: ChartTitle = None
        self.__format: ChartFormat = None
        self.__series_groups: ChartSeriesGroupCollection = None

    @property
    def axes(self) -> ChartAxisCollection:
        if self.__axes is None:
            self.__axes = ChartAxisCollection(self.__chart_space)
        return self.__axes

    @property
    def axis_x(self) -> ChartAxis:
        return self.plot_area.primary_x_axis

    @property
    def axis_y(self) -> ChartAxis:
        return self.plot_area.primary_y_axis

    @property
    def axis_z(self) -> ChartAxis:
        return self.plot_area.z_axis

    @property
    def chart_format(self) -> DmlChartFormat:
        return self.__chart_space.chart_format

    @property
    def chart_space(self) -> DmlChartSpace:
        return self.__chart_space

    @property
    def data_table(self) -> ChartDataTable:
        if self.plot_area.data_table is None:
            self.plot_area.data_table = ChartDataTable.create_data_table_with_default_format(self.plot_area)
        return self.plot_area.data_table

    @property
    def document(self) -> DocumentBase:
        return self.__chart_space.dml.document

    @property
    def fill(self) -> DmlFill:
        return self.chart_space.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.chart_space.sp_pr.fill = value

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_format_defined(self) -> bool:
        return not self.chart_space.sp_pr.is_empty

    @property
    def legend(self) -> ChartLegend:
        if self.chart_format.legend is None:
            self.chart_format.legend = ChartLegend(self.chart_format)
        return self.chart_format.legend

    def materialize_sp_pr(self) -> None:
        # Do nothing for a chart.
        pass

    @property
    def outline(self) -> DmlOutline:
        return self.chart_space.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.chart_space.sp_pr.outline = value

    @property
    def plot_area(self) -> DmlChartPlotArea:
        return self.chart_format.plot_area

    @property
    def series(self) -> ChartSeriesCollection:
        if self.__series_collection is None:
            self.__series_collection = ChartSeriesCollection(self.plot_area)
        return self.__series_collection

    @property
    def series_groups(self) -> ChartSeriesGroupCollection:
        if self.__series_groups is None:
            self.__series_groups = ChartSeriesGroupCollection(self.__chart_space)
        return self.__series_groups

    @property
    def shape_type(self) -> ChartShapeType:
        # Not supported by a chart.
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        # Not supported by a chart.
        pass

    @property
    def source_full_name(self) -> str:
        return self.__chart_space.linked_data

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.__chart_space.linked_data = value

    @property
    def style(self) -> ChartStyle:
        if self.chart_space.dml_chart_style is not None:
            return chartstyleresolver.get_chart_style(self.chart_space.dml_chart_style.int_id)
        return ChartStyle.Normal

    @style.setter
    def style(self, value: ChartStyle) -> None:
        self.chart_space.set_chart_style(value)

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.document.get_theme_internal()

    @property
    def title(self) -> ChartTitle:
        if self.__title is None:
            self.__title = ChartTitle(self.chart_format)
        return self.__title


from inspect import getattr_static as _static

Chart.__init__ = _api.keywords(_static(Chart, '__init__'), False, [['dmlChartSpace']])
