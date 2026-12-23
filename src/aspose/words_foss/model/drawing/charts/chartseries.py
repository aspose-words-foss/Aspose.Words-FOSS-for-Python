from __future__ import annotations
from aspose.words_foss.model.drawing.charts.chartseries_partial_part_1 import ChartSeries_partial_part_1
from aspose.words_foss.model.drawing.charts.chartseries_partial_part_2 import ChartSeries_partial_part_2
from aspose.words_foss.model.drawing.charts.chartseries_partial_part_3 import ChartSeries_partial_part_3
from aspose.words_foss.model.drawing.charts.ichartdatapoint import IChartDataPoint
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.simpletypes.barshape import BarShape
    from aspose.words_foss.model.drawing.charts.bubblesizecollection import BubbleSizeCollection
    from aspose.words_foss.model.drawing.charts.chartdatapoint import ChartDataPoint
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.chartxvaluecollection import ChartXValueCollection
    from aspose.words_foss.model.drawing.charts.chartyvaluecollection import ChartYValueCollection
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutpr import DmlChartSeriesLayoutPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecolors import DmlChartValueColors
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    BarShape = _lazy_import(globals(), 'BarShape', 'aspose.words_foss.model.drawing.charts.core.simpletypes.barshape', 'BarShape')
    ChartDataPoint = _lazy_import(globals(), 'ChartDataPoint', 'aspose.words_foss.model.drawing.charts.chartdatapoint', 'ChartDataPoint')
    DmlChartDataAnalyzer = _lazy_import(globals(), 'DmlChartDataAnalyzer', 'aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer', 'DmlChartDataAnalyzer')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')


class ChartSeries(ChartSeries_partial_part_1, ChartSeries_partial_part_2, ChartSeries_partial_part_3, IChartDataPoint, IDmlExtensionListSource):
    __default_bubble_size: float = float("nan")

    def __init__(self, chart: DmlChart) -> None:
        from aspose.words_foss.model.drawing.charts.chartdatapointcollection import ChartDataPointCollection

        self.__ordered_x_values_array: list[DmlChartValue] = None
        self.__index: int = 0
        self.__order: int = 0
        self.__smooth: bool = False
        self.__smooth_explicitly_set: bool = False
        self.__shape: BarShape = BarShape.None_
        self.__x: DmlChartDimensionData = None
        self.__inherited_x_val: DmlChartDimensionData = None
        self.__y: DmlChartDimensionData = None
        self.__size: DmlChartDimensionData = None
        self.__data_labels_range_data: DmlChartDimensionData = None
        self.__x_values: ChartXValueCollection = None
        self.__y_values: ChartYValueCollection = None
        self.__bubble_sizes: BubbleSizeCollection = None
        self.__d_lbls: "ChartDataLabelCollection" = None
        self.__trendlines: "list[DmlChartTrendline]" = []
        self.__tx: DmlChartTx = None
        self.__default_d_pt: ChartDataPoint = None
        self.__d_pt_collection: "ChartDataPointCollection" = None
        self.__x_err_bars: "DmlChartErrorBars" = None
        self.__y_err_bars: "DmlChartErrorBars" = None
        self.__chart: DmlChart = None
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__value_colors: DmlChartValueColors = None
        self.__layout_type: SeriesLayout = SeriesLayout(0)
        self.__hidden: bool = False
        self.__owner: "ChartSeries" = None
        self.__unique_id: str = None
        self.__format_index: int = -1
        self.__data_id: int = -1
        self.__axis_id: int = -1
        self.__layout_pr: DmlChartSeriesLayoutPr = None
        self.__data_analyzer: DmlChartDataAnalyzer = DmlChartDataAnalyzer()
        self.__data_provider: "ChartSeriesDataProvider" = None
        self.__has_data_labels: bool = False

        self.__d_pt_collection = ChartDataPointCollection(self)
        self.__chart = chart

    @property
    def axis_id(self) -> int:
        return self.__axis_id

    @axis_id.setter
    def axis_id(self, value: int) -> None:
        self.__axis_id = value

    @property
    def bubble_3_d(self) -> bool:
        return self.default_data_point.bubble_3_d

    @bubble_3_d.setter
    def bubble_3_d(self, value: bool) -> None:
        self.default_data_point.bubble_3_d = value

    def copy_format_from(self, dataPointIndex: int) -> None:
        # The upper bound of the index is currently not checked because we cannot calculate DataPoints.Count
        # exactly for some chart types of MS Word 2016 (the same behavior as in the 'DataPoints.this' property).
        argumentutil.check_non_negative(dataPointIndex, "dataPointIndex")

        # To copy format from a data point of this series, we need to merge its changed properties to default
        # data point properties.
        self.default_data_point.merge_format_from(self.data_points[dataPointIndex])

    @property
    def data_analyzer(self) -> DmlChartDataAnalyzer:
        return self.__data_analyzer

    @property
    def data_points(self) -> "ChartDataPointCollection":
        return self.__d_pt_collection

    @property
    def default_data_point(self) -> ChartDataPoint:
        if self.__default_d_pt is None:
            self.__default_d_pt = ChartDataPoint(self.__chart)

        return self.__default_d_pt

    @property
    def explosion(self) -> int:
        return self.default_data_point.explosion

    @explosion.setter
    def explosion(self, value: int) -> None:
        self.default_data_point.explosion = value

    @property
    def format(self) -> ChartFormat:
        return self.default_data_point.format

    @property
    def format_index(self) -> int:
        return self.__format_index

    @format_index.setter
    def format_index(self, value: int) -> None:
        self.__format_index = value

    @property
    def hidden(self) -> bool:
        return self.__hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.__hidden = value

    @property
    def invert_if_negative(self) -> bool:
        return self.default_data_point.invert_if_negative

    @invert_if_negative.setter
    def invert_if_negative(self, value: bool) -> None:
        self.default_data_point.invert_if_negative = value

    @property
    def marker(self) -> ChartMarker:
        return self.default_data_point.marker

    @property
    def order(self) -> int:
        return self.__order

    @order.setter
    def order(self, value: int) -> None:
        self.__order = value

    @property
    def owner(self) -> "ChartSeries":
        return self.__owner

    @owner.setter
    def owner(self, value: "ChartSeries") -> None:
        self.__owner = value

    def set_chart(self, chart: DmlChart) -> None:
        self.__chart = chart

        if self.__default_d_pt is not None:
            self.__default_d_pt.set_chart(chart)

        for data_point in self.__d_pt_collection.materialized_data_points:
            data_point.set_chart(chart)

        if self.__d_lbls is not None:
            self.__d_lbls.set_chart(chart, self)

    @property
    def shape(self) -> BarShape:
        return self.__shape

    @shape.setter
    def shape(self, value: BarShape) -> None:
        self.__shape = value

    @property
    def smooth(self) -> bool:
        return self.__smooth

    @smooth.setter
    def smooth(self, value: bool) -> None:
        self.__smooth = value
        self.__smooth_explicitly_set = True

    @property
    def smooth_explicitly_set(self) -> bool:
        return self.__smooth_explicitly_set

    @property
    def unique_id(self) -> str:
        return self.__unique_id

    @unique_id.setter
    def unique_id(self, value: str) -> None:
        self.__unique_id = value

    bubble_3d = bubble_3_d


from inspect import getattr_static as _static

ChartSeries.copy_format_from = _api.keywords(_static(ChartSeries, 'copy_format_from'), False, [['dataPointIndex']])
