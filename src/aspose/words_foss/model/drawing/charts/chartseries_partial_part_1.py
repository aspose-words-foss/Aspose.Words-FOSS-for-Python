from __future__ import annotations
import copy
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.bubblesizecollection import BubbleSizeCollection
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutpr import DmlChartSeriesLayoutPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecolors import DmlChartValueColors
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection import ErrorBarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    BubbleSizeCollection = _lazy_import(globals(), 'BubbleSizeCollection', 'aspose.words_foss.model.drawing.charts.bubblesizecollection', 'BubbleSizeCollection')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlChartDimensionData = _lazy_import(globals(), 'DmlChartDimensionData', 'aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata', 'DmlChartDimensionData')
    DmlChartSeriesLayoutPr = _lazy_import(globals(), 'DmlChartSeriesLayoutPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutpr', 'DmlChartSeriesLayoutPr')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    DmlChartTx = _lazy_import(globals(), 'DmlChartTx', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx', 'DmlChartTx')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlExtension = _lazy_import(globals(), 'DmlExtension', 'aspose.words_foss.model.drawing.core.dml.dmlextension', 'DmlExtension')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ErrorBarDirection = _lazy_import(globals(), 'ErrorBarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection', 'ErrorBarDirection')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider import ChartSeriesDataProvider
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharterrorbars import DmlChartErrorBars
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline


class ChartSeries_partial_part_1:
    def add_error_bars(self, errorBars: 'DmlChartErrorBars') -> None:
        errorBars.set_series(self)

        if errorBars.err_dir == ErrorBarDirection.X:
            self._ChartSeries__x_err_bars = errorBars
        else:
            self._ChartSeries__y_err_bars = errorBars

    def add_trendline(self, trendline: 'DmlChartTrendline') -> None:
        trendline.set_series(self)
        self._ChartSeries__trendlines.append(trendline)

    @property
    def bubble_sizes(self) -> BubbleSizeCollection:
        if self._ChartSeries__bubble_sizes is None:
            if self.data_provider.is_bubble_size_supported and self.size.values is None:
                self.size.values = DmlChartValueCollection(DmlChartValueType.Numeric)

            self._ChartSeries__bubble_sizes = BubbleSizeCollection(self.data_provider)

        return self._ChartSeries__bubble_sizes

    @property
    def chart(self) -> 'DmlChart':
        return self._ChartSeries__chart

    def clone(self) -> 'ChartSeries':
        lhs = copy.copy(self)

        if self._ChartSeries__default_d_pt is not None:
            lhs._ChartSeries__default_d_pt = self._ChartSeries__default_d_pt.clone()

        if self.is_chart_ex_chart:
            # Data is cloned when cloning chart space.
            lhs._ChartSeries__x = None
            lhs._ChartSeries__y = None
            lhs._ChartSeries__size = None
        else:
            if self._ChartSeries__x is not None:
                lhs._ChartSeries__x = self._ChartSeries__x.clone()

            if self._ChartSeries__y is not None:
                lhs._ChartSeries__y = self._ChartSeries__y.clone()

            if self._ChartSeries__size is not None:
                lhs._ChartSeries__size = self._ChartSeries__size.clone()

        if self._ChartSeries__x_err_bars is not None:
            lhs._ChartSeries__x_err_bars = self._ChartSeries__x_err_bars.clone()
            lhs._ChartSeries__x_err_bars.set_series(lhs)

        if self._ChartSeries__y_err_bars is not None:
            lhs._ChartSeries__y_err_bars = self._ChartSeries__y_err_bars.clone()
            lhs._ChartSeries__y_err_bars.set_series(lhs)

        if self._ChartSeries__tx is not None:
            lhs._ChartSeries__tx = self._ChartSeries__tx.clone()

        if self._ChartSeries__d_lbls is not None:
            lhs._ChartSeries__d_lbls = self._ChartSeries__d_lbls.clone()
        if lhs.has_data_labels != self.has_data_labels:
            lhs.set_has_data_labels(self.has_data_labels)

        lhs._ChartSeries__trendlines = []
        for trendline in self._ChartSeries__trendlines:
            cloned = trendline.clone()
            cloned.set_series(lhs)
            lhs._ChartSeries__trendlines.append(cloned)

        lhs._ChartSeries__d_pt_collection = self._ChartSeries__d_pt_collection.clone()
        lhs._ChartSeries__d_pt_collection.set_series(lhs)

        if self._ChartSeries__layout_pr is not None:
            lhs._ChartSeries__layout_pr = self._ChartSeries__layout_pr.clone()

        if self._ChartSeries__value_colors is not None:
            lhs._ChartSeries__value_colors = self._ChartSeries__value_colors.clone()

        if self._ChartSeries__extensions is not None:
            lhs._ChartSeries__extensions = DmlExtensionListSource.clone_extensions(
                self._ChartSeries__extensions
            )

        lhs._ChartSeries__inherited_x_val = None
        lhs._ChartSeries__x_values = None
        lhs._ChartSeries__y_values = None
        lhs._ChartSeries__bubble_sizes = None
        lhs._ChartSeries__data_provider = None

        return lhs

    @property
    def data_labels(self) -> 'ChartDataLabelCollection':
        from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection

        if self._ChartSeries__d_lbls is None:
            self._ChartSeries__d_lbls = ChartDataLabelCollection(self._ChartSeries__chart, self)

        return self._ChartSeries__d_lbls

    @data_labels.setter
    def data_labels(self, value: 'ChartDataLabelCollection') -> None:
        self._ChartSeries__d_lbls = value

    @property
    def data_labels_range_data(self) -> DmlChartDimensionData:
        if self._ChartSeries__data_labels_range_data is None:
            if self._ChartSeries__extensions is None:
                self._ChartSeries__extensions = StringToObjDictionary()

            extension = DmlExtension.get_or_create_extension(
                self._ChartSeries__extensions, dmlextensionuri.Filtering
            )

            self._ChartSeries__data_labels_range_data = DmlChartDimensionData(
                extension.data_labels_range_data
            )

        return self._ChartSeries__data_labels_range_data

    @property
    def data_provider(self) -> 'ChartSeriesDataProvider':
        from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider import ChartSeriesDataProvider

        if self._ChartSeries__data_provider is None:
            self._ChartSeries__data_provider = ChartSeriesDataProvider(self)

        return self._ChartSeries__data_provider

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self._ChartSeries__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self._ChartSeries__extensions = value

    @property
    def has_data_labels(self) -> bool:
        return self._ChartSeries__has_data_labels

    @has_data_labels.setter
    def has_data_labels(self, value: bool) -> None:
        if self._ChartSeries__has_data_labels == value:
            return

        self._ChartSeries__has_data_labels = value
        if self._ChartSeries__has_data_labels:
            self.chart.chart_space.apply_chart_style(self.data_labels)

    @property
    def has_data_labels_range_data(self) -> bool:
        if self._ChartSeries__data_labels_range_data is not None:
            return self._ChartSeries__data_labels_range_data.data is not None

        if self._ChartSeries__extensions is None:
            return False

        extension = self._ChartSeries__extensions[dmlextensionuri.Filtering]
        if extension is None:
            return False

        return extension.data_labels_range_data.values is not None

    @property
    def index(self) -> int:
        return self._ChartSeries__index

    @index.setter
    def index(self, value: int) -> None:
        self._ChartSeries__index = value

    @property
    def is_bubble_chart_series(self) -> bool:
        return self.chart.is_bubble_chart

    @property
    def is_chart_ex_chart(self) -> bool:
        return self._ChartSeries__chart.is_chart_ex

    @property
    def is_pie_chart_series(self) -> bool:
        return self.chart.is_pie_chart

    @property
    def is_scatter_chart_series(self) -> bool:
        if self.chart.chart_type == DmlChartType.ScatterChart:
            return True
        return self.is_bubble_chart_series

    @property
    def layout_pr(self) -> DmlChartSeriesLayoutPr:
        if self._ChartSeries__layout_pr is None:
            self._ChartSeries__layout_pr = DmlChartSeriesLayoutPr()
        return self._ChartSeries__layout_pr

    @property
    def name(self) -> str:
        if self.tx is None:
            return "Series" + str(self.index + 1)
        return self.tx.get_text()

    @name.setter
    def name(self, value: str) -> None:
        if not stringutil.has_chars(value):
            # Reset series name to default. Set Tx to null, in this case getter returns default series name 'SeriesN'.
            self.tx = None
            self.chart.warn(
                WarningType.DataLoss,
                "Series name cannot be empty, name as Series plus one based index will be generated.",
            )
            return

        if self.tx is None:
            self.tx = DmlChartTx()

        self.tx.plain_text = value

    @property
    def series_type(self) -> ChartSeriesType:
        chart_type = self.chart.chart_type
        if chart_type in (
            DmlChartType.AreaChart,
            DmlChartType.Area3DChart,
            DmlChartType.BarChart,
            DmlChartType.Bar3DChart,
            DmlChartType.BubbleChart,
            DmlChartType.DoughnutChart,
            DmlChartType.LineChart,
            DmlChartType.Line3DChart,
            DmlChartType.OfPieChart,
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.RadarChart,
            DmlChartType.ScatterChart,
            DmlChartType.StockChart,
            DmlChartType.SurfaceChart,
            DmlChartType.Surface3DChart,
        ):
            return self.chart.default_series_type

        if chart_type == DmlChartType.ChartExChart:
            layout_type = self._ChartSeries__layout_type
            if layout_type == SeriesLayout.BoxWhisker:
                return ChartSeriesType.BoxAndWhisker
            if layout_type == SeriesLayout.ClusteredColumn:
                if self.layout_pr.is_aggregation:
                    return ChartSeriesType.Pareto
                return ChartSeriesType.Histogram
            if layout_type == SeriesLayout.Funnel:
                return ChartSeriesType.Funnel
            if layout_type == SeriesLayout.ParetoLine:
                return ChartSeriesType.ParetoLine
            if layout_type == SeriesLayout.RegionMap:
                return ChartSeriesType.RegionMap
            if layout_type == SeriesLayout.Sunburst:
                return ChartSeriesType.Sunburst
            if layout_type == SeriesLayout.Treemap:
                return ChartSeriesType.Treemap
            if layout_type == SeriesLayout.Waterfall:
                return ChartSeriesType.Waterfall
            raise InvalidOperationException("Unknown chart of Word 2016 or later.")

        raise InvalidOperationException("Unknown chart type.")

    def set_has_data_labels(self, value: bool) -> None:
        self._ChartSeries__has_data_labels = value

    @property
    def size(self) -> DmlChartDimensionData:
        if self._ChartSeries__size is None:
            self._ChartSeries__size = DmlChartDimensionData(DmlChartDataSource())

        return self._ChartSeries__size

    @property
    def trendlines(self) -> 'list[DmlChartTrendline]':
        return self._ChartSeries__trendlines

    @property
    def tx(self) -> DmlChartTx:
        return self._ChartSeries__tx

    @tx.setter
    def tx(self, value: DmlChartTx) -> None:
        self._ChartSeries__tx = value

    @property
    def value_colors(self) -> DmlChartValueColors:
        return self._ChartSeries__value_colors

    @value_colors.setter
    def value_colors(self, value: DmlChartValueColors) -> None:
        self._ChartSeries__value_colors = value

    @property
    def x_error_bars(self) -> 'DmlChartErrorBars':
        return self._ChartSeries__x_err_bars

    @property
    def y_error_bars(self) -> 'DmlChartErrorBars':
        return self._ChartSeries__y_err_bars