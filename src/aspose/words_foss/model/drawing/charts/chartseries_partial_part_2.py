from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.chartxvaluecollection import ChartXValueCollection
    from aspose.words_foss.model.drawing.charts.chartyvaluecollection import ChartYValueCollection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr import DmlChartBinningAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr import DmlChartBinningPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr import DmlChartSeriesLayoutAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside import IntervalClosedSide
    from aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout import ParentLabelLayout
    from aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod import QuartileMethod
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
    from aspose.words_foss.model.document.warningtype import WarningType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    ChartXValueCollection = _lazy_import(globals(), 'ChartXValueCollection', 'aspose.words_foss.model.drawing.charts.chartxvaluecollection', 'ChartXValueCollection')
    ChartYValueCollection = _lazy_import(globals(), 'ChartYValueCollection', 'aspose.words_foss.model.drawing.charts.chartyvaluecollection', 'ChartYValueCollection')
    DimensionType = _lazy_import(globals(), 'DimensionType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype', 'DimensionType')
    DmlChartBinningAttr = _lazy_import(globals(), 'DmlChartBinningAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr', 'DmlChartBinningAttr')
    DmlChartBinningPr = _lazy_import(globals(), 'DmlChartBinningPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr', 'DmlChartBinningPr')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlChartDimensionData = _lazy_import(globals(), 'DmlChartDimensionData', 'aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata', 'DmlChartDimensionData')
    DmlChartSeriesLayoutAttr = _lazy_import(globals(), 'DmlChartSeriesLayoutAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr', 'DmlChartSeriesLayoutAttr')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    IntervalClosedSide = _lazy_import(globals(), 'IntervalClosedSide', 'aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside', 'IntervalClosedSide')
    ParentLabelLayout = _lazy_import(globals(), 'ParentLabelLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout', 'ParentLabelLayout')
    QuartileMethod = _lazy_import(globals(), 'QuartileMethod', 'aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod', 'QuartileMethod')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartxvalue import ChartXValue
    from aspose.words_foss.model.drawing.charts.chartyvalue import ChartYValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata import DmlChartData


class ChartSeries_partial_part_2:
    @overload
    def add(self, xValue: ChartXValue, /) -> None: ...
    @overload
    def add(self, xValue: ChartXValue, yValue: ChartYValue, /) -> None: ...
    @overload
    def add(self, xValue: ChartXValue, yValue: ChartYValue, bubbleSize: float, /) -> None: ...
    def add(self, xValue: ChartXValue, yValue: ChartYValue = ..., bubbleSize: float = ..., /) -> None:
        from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries

        self.ensure_adding_values_supported()
        if yValue is ...:
            self.data_provider.add_value(xValue, None, ChartSeries._ChartSeries__default_bubble_size)
            return
        if not self.data_provider.is_y_value_supported:
            self._ChartSeries__chart.warn(WarningType.DataLoss, warningstrings.CannotSetYValue)
        if bubbleSize is ...:
            bubbleSize = ChartSeries._ChartSeries__default_bubble_size
        elif not self.data_provider.is_bubble_size_supported:
            self._ChartSeries__chart.warn(WarningType.DataLoss, warningstrings.CannotSetBubbleSize)
        self.data_provider.add_value(xValue, yValue, bubbleSize)

    @property
    def chart_ex_chart_data(self) -> DmlChartData:
        if (not self.is_chart_ex_chart) or (self._ChartSeries__data_id < 0) or (self._ChartSeries__chart.chart_space is None):
            return None
        return self._ChartSeries__chart.chart_space.data[self._ChartSeries__data_id]

    def clear(self) -> None:
        self.clear_values()
        self.data_points.clear_format()
        self.data_labels.clear_format()

    def clear_values(self) -> None:
        self.data_provider.remove_all_values()

    def configure_chart_ex_layout(self, seriesType: ChartSeriesType) -> None:
        if not self.is_chart_ex_chart:
            return
        if seriesType == ChartSeriesType.Treemap:
            self.layout_type = SeriesLayout.Treemap
            self.layout_pr.set_property(DmlChartSeriesLayoutAttr.ParentLabelLayout, ParentLabelLayout.Overlapping)
            self.data_labels.label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, ChartDataLabelPosition.InsideEnd)
        elif seriesType == ChartSeriesType.Sunburst:
            self.layout_type = SeriesLayout.Sunburst
            self.data_labels.label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, ChartDataLabelPosition.Center)
        elif seriesType == ChartSeriesType.Histogram:
            self.layout_type = SeriesLayout.ClusteredColumn
            self.layout_pr.binning = DmlChartBinningPr()
            self.layout_pr.binning.set_property(DmlChartBinningAttr.IntervalClosed, IntervalClosedSide.Right)
        elif seriesType == ChartSeriesType.Pareto:
            self.layout_type = SeriesLayout.ClusteredColumn
            self.layout_pr.is_aggregation = True
        elif seriesType == ChartSeriesType.BoxAndWhisker:
            self.layout_type = SeriesLayout.BoxWhisker
            self.layout_pr.is_mean_line_visible = False
            self.layout_pr.is_mean_marker_visible = True
            self.layout_pr.is_non_outliers_visible = False
            self.layout_pr.is_outliers_visible = True
            self.layout_pr.quartile_method = QuartileMethod.ExclusiveMedian
        elif seriesType == ChartSeriesType.Waterfall:
            self.layout_type = SeriesLayout.Waterfall
            self.data_labels.label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, ChartDataLabelPosition.OutsideEnd)
        elif seriesType == ChartSeriesType.Funnel:
            self.layout_type = SeriesLayout.Funnel
        else:
            pass

    def create_chart_ex_data_storage(self) -> None:
        if not self.is_chart_ex_chart:
            return
        data = self.chart.chart_space.data.add()
        self._ChartSeries__data_id = data.id

        x_data_source = DmlChartDataSource()
        data.data_sources.append(x_data_source)
        self._ChartSeries__x = DmlChartDimensionData(x_data_source)

        # Histogram charts do not have Y values.
        if self.chart.series_type != ChartSeriesType.Histogram:
            y_data_source = DmlChartDataSource()
            data.data_sources.append(y_data_source)
            self._ChartSeries__y = DmlChartDimensionData(y_data_source)

    @property
    def data_id(self) -> int:
        return self._ChartSeries__data_id

    @data_id.setter
    def data_id(self, value: int) -> None:
        self._ChartSeries__data_id = value

    def ensure_adding_values_supported(self) -> None:
        if (
            (not self.data_provider.is_x_value_supported)
            and (not self.data_provider.is_y_value_supported)
            and (not self.data_provider.is_bubble_size_supported)
        ):
            raise InvalidOperationException("This series type cannot have data.")

    @overload
    def insert(self, index: int, xValue: ChartXValue, /) -> None: ...
    @overload
    def insert(self, index: int, xValue: ChartXValue, yValue: ChartYValue, /) -> None: ...
    @overload
    def insert(self, index: int, xValue: ChartXValue, yValue: ChartYValue, bubbleSize: float, /) -> None: ...
    def insert(self, index: int, xValue: ChartXValue, yValue: ChartYValue = ..., bubbleSize: float = ..., /) -> None:
        from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries

        self.ensure_adding_values_supported()
        if yValue is ...:
            self.insert_core(index, xValue, None, ChartSeries._ChartSeries__default_bubble_size)
            return
        if not self.data_provider.is_y_value_supported:
            self._ChartSeries__chart.warn(WarningType.DataLoss, warningstrings.CannotSetYValue)
        if bubbleSize is ...:
            bubbleSize = ChartSeries._ChartSeries__default_bubble_size
        elif not self.data_provider.is_bubble_size_supported:
            self._ChartSeries__chart.warn(WarningType.DataLoss, warningstrings.CannotSetBubbleSize)
        self.insert_core(index, xValue, yValue, bubbleSize)

    def insert_core(self, index: int, xValue: ChartXValue, yValue: ChartYValue, bubbleSize: float) -> None:
        if (index < 0) or (index > self.data_provider.value_count):
            raise ArgumentOutOfRangeException("index")
        self.data_provider.insert_value(index, xValue, yValue, bubbleSize)

    @property
    def is_box_and_whisker_chart_series(self) -> bool:
        return self.is_chart_ex_chart and (self._ChartSeries__layout_type == SeriesLayout.BoxWhisker)

    @property
    def is_histogram_chart(self) -> bool:
        return (
            self.is_chart_ex_chart
            and (self._ChartSeries__layout_type == SeriesLayout.ClusteredColumn)
            and not self.layout_pr.is_aggregation
        )

    @property
    def layout_type(self) -> SeriesLayout:
        return self._ChartSeries__layout_type

    @layout_type.setter
    def layout_type(self, value: SeriesLayout) -> None:
        self._ChartSeries__layout_type = value

    def remove(self, index: int) -> None:
        if (index < 0) or (index >= self.data_provider.value_count):
            raise ArgumentOutOfRangeException("index")
        self.data_provider.remove_value(index)

    def set_x_values(self, values: DmlChartValueCollection) -> None:
        self.x.values = values
        self.x.dimension_type = self.x_dimension_type

    def set_y_values(self, values: DmlChartValueCollection) -> None:
        self.y.values = values
        self.y.dimension_type = self.y_dimension_type

    @property
    def x(self) -> DmlChartDimensionData:
        if self._ChartSeries__x is None:
            chart_ex_data = self.chart_ex_chart_data
            if chart_ex_data is not None:
                data_source = chart_ex_data.get_data_source(self.x_dimension_type)
            else:
                data_source = DmlChartDataSource()
            self._ChartSeries__x = DmlChartDimensionData(data_source)
        return self._ChartSeries__x

    @property
    def x_dimension_type(self) -> DimensionType:
        # Histogram chart has only 'val' dimension, which relates to X values.
        return DimensionType.Value if self.is_histogram_chart else DimensionType.Category

    @property
    def x_values(self) -> ChartXValueCollection:
        if self._ChartSeries__x_values is None:
            if self.data_provider.is_x_value_supported and (self.x.values is None):
                self.x.values = DmlChartValueCollection(DmlChartValueType.Numeric)
            self._ChartSeries__x_values = ChartXValueCollection(self.data_provider)
        return self._ChartSeries__x_values

    @property
    def y(self) -> DmlChartDimensionData:
        if self._ChartSeries__y is None:
            # A Histogram chart has only X values.
            chart_ex_data = self.chart_ex_chart_data
            if (chart_ex_data is not None) and (not self.is_histogram_chart):
                data_source = chart_ex_data.get_data_source(self.y_dimension_type)
            else:
                data_source = DmlChartDataSource()
            self._ChartSeries__y = DmlChartDimensionData(data_source)
        return self._ChartSeries__y

    @property
    def y_dimension_type(self) -> DimensionType:
        if self.layout_type in (SeriesLayout.Treemap, SeriesLayout.Sunburst):
            return DimensionType.Size
        if self.layout_type == SeriesLayout.RegionMap:
            return DimensionType.ColorValue
        return DimensionType.Value

    @property
    def y_values(self) -> ChartYValueCollection:
        if self._ChartSeries__y_values is None:
            if self.data_provider.is_y_value_supported and (self.y.values is None):
                self.y.values = DmlChartValueCollection(DmlChartValueType.Numeric)
            self._ChartSeries__y_values = ChartYValueCollection(self.data_provider)
        return self._ChartSeries__y_values


from inspect import getattr_static as _static

ChartSeries_partial_part_2.add = _api.keywords(_static(ChartSeries_partial_part_2, 'add'), False, [['xValue'], ['xValue', 'yValue'], ['xValue', 'yValue', 'bubbleSize']])
ChartSeries_partial_part_2.insert = _api.keywords(_static(ChartSeries_partial_part_2, 'insert'), False, [['index', 'xValue'], ['index', 'xValue', 'yValue'], ['index', 'xValue', 'yValue', 'bubbleSize']])
