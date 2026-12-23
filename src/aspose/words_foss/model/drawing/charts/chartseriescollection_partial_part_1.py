from __future__ import annotations

import datetime
import math
from typing import Iterator, overload


from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.chartmultilevelvalue import ChartMultilevelValue
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlbubblechart import DmlBubbleChart
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue import DmlChartMultiLvlNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue import DmlChartMultiLvlStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.model.document import warningstrings
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ChartMultilevelValue = _lazy_import(globals(), 'ChartMultilevelValue', 'aspose.words_foss.model.drawing.charts.chartmultilevelvalue', 'ChartMultilevelValue')
    ChartNumberFormat = _lazy_import(globals(), 'ChartNumberFormat', 'aspose.words_foss.model.drawing.charts.chartnumberformat', 'ChartNumberFormat')
    ChartSeries = _lazy_import(globals(), 'ChartSeries', 'aspose.words_foss.model.drawing.charts.chartseries', 'ChartSeries')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlBubbleChart = _lazy_import(globals(), 'DmlBubbleChart', 'aspose.words_foss.model.drawing.charts.core.dmlbubblechart', 'DmlBubbleChart')
    DmlChart = _lazy_import(globals(), 'DmlChart', 'aspose.words_foss.model.drawing.charts.core.dmlchart', 'DmlChart')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartMultiLvlNumValue = _lazy_import(globals(), 'DmlChartMultiLvlNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue', 'DmlChartMultiLvlNumValue')
    DmlChartMultiLvlStrValue = _lazy_import(globals(), 'DmlChartMultiLvlStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue', 'DmlChartMultiLvlStrValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class ChartSeriesCollection_partial_part_1:
    @overload
    def add(self, seriesName: str, categories: list[str], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, categories: list[str], values: list[float], isSubtotal: list[bool], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, xValues: list[float], yValues: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, dates: list[datetime.datetime], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, xValues: list[float], yValues: list[float], bubbleSizes: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, categories: list[ChartMultilevelValue], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, seriesName: str, xValues: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, categories: list[str], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, xValues: list[float], yValues: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, dates: list[datetime.datetime], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, xValues: list[float], yValues: list[float], bubbleSizes: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, categories: list[ChartMultilevelValue], values: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, xValues: list[float], /) -> ChartSeries: ...
    @overload
    def add(self, dmlChart: DmlChart, seriesName: str, categories: list[str], yValues: list[float], isSubtotal: list[bool], /) -> ChartSeries: ...
    def add(self, seriesName: str | DmlChart, categories: list[str] | list[float] | list[datetime.datetime] | list[ChartMultilevelValue] | str, values: list[float] | list[str] | list[datetime.datetime] | list[ChartMultilevelValue] = ..., isSubtotal: list[bool] | list[float] = ..., bubbleSizes: list[float] | list[bool] = ..., /) -> ChartSeries:
        public = not isinstance(seriesName, DmlChart)
        if public:
            dml_chart = self.destination_chart
            series_name = seriesName
            data = [categories, values, isSubtotal, bubbleSizes]
        else:
            dml_chart = seriesName
            series_name = categories
            data = [values, isSubtotal, bubbleSizes]
        while data and data[-1] is ...:
            data.pop()

        def probe(arr):
            if arr is None:
                return None
            return next((x for x in arr if x is not None), None)

        if len(data) == 1:
            x_values = data[0]
            if x_values is None:
                raise ArgumentException("Data array must not be null.")
            if len(x_values) == 0:
                raise ArgumentException("Data array must not be empty.")
            # Need to provide Y values for non-Histogram charts, otherwise there is an exception when writing the document.
            y_values = (self.generate_array_of_na_n(len(x_values))
                        if dml_chart.series_type != ChartSeriesType.Histogram else None)
            series = self.add_core(dml_chart, series_name, y_values)
            series.set_x_values(self.collect_num_values(x_values, dml_chart.is_chart_ex))
        elif len(data) == 2:
            first, second = data
            if first is None or second is None:
                raise ArgumentException("Data arrays must not be null.")
            if len(first) <= 0 or len(second) <= 0:
                raise ArgumentException("Data arrays must not be empty.")
            if len(first) != len(second):
                raise ArgumentException("Data arrays must be of the same size.")
            item = probe(first)
            series = self.add_core(dml_chart, series_name, second)
            if isinstance(item, str):
                series.set_x_values(self.collect_string_values(first, dml_chart.is_chart_ex))
            elif isinstance(item, datetime.datetime):
                series.set_x_values(self.collect_date_values(first, dml_chart.is_chart_ex))
                # WORDSNET-16119 Mark the category axis as date/time. (Except radar chart like MS Word does.)
                if not dml_chart.is_radar_chart:
                    dml_chart.set_x_axis_date_category_attribute(True)
            elif isinstance(item, ChartMultilevelValue):
                series.set_x_values(self.collect_multilevel_values(first))
            else:
                series.set_x_values(self.collect_num_values(first, dml_chart.is_chart_ex))
        else:
            first, second, third = data
            if isinstance(probe(first), str) or isinstance(probe(third), bool):
                if first is None or second is None or third is None:
                    raise ArgumentException("Data arrays must not be null.")
                if len(first) == 0 or len(second) == 0 or len(third) == 0:
                    raise ArgumentException("Data arrays must not be empty.")
                if len(first) != len(second) or len(first) != len(third):
                    raise ArgumentException("Data arrays must be of the same size.")
                series = self.add_core(dml_chart, series_name, second)
                series.set_x_values(self.collect_string_values(first, dml_chart.is_chart_ex))
                if dml_chart.series_type == ChartSeriesType.Waterfall:
                    self.fill_sub_total_indexes(series, third)
            else:
                if first is None or second is None:
                    raise ArgumentException("Data arrays must not be null.")
                if len(first) <= 0 or len(second) <= 0:
                    raise ArgumentException("Data arrays must not be empty.")
                if len(first) != len(second):
                    raise ArgumentException("Data arrays must be of the same size.")
                if dml_chart.chart_type != DmlChartType.BubbleChart:
                    dml_chart.warn(WarningType.DataLoss, warningstrings.CannotSetBubbleSize)
                series = self.add_core(dml_chart, series_name, second)
                series.default_data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Bubble3D,
                    isinstance(series.chart, DmlBubbleChart) and series.chart.bubble_3_d)
                series.set_x_values(self.collect_num_values(first, dml_chart.is_chart_ex))
                if third is not None:
                    series.size.values = self.collect_num_values(third, dml_chart.is_chart_ex)

        if public:
            return self.apply_style(series)
        return series

    def add_core(self, dmlChart: DmlChart, seriesName: str, values: list[float]) -> ChartSeries:
        from aspose.words_foss.model.drawing.charts.chartseriescollection import ChartSeriesCollection

        series = ChartSeries(dmlChart)
        series.name = seriesName
        series.configure_chart_ex_layout(dmlChart.series_type)
        series.create_chart_ex_data_storage()

        ChartSeriesCollection.set_series_typed_properties(series)

        if values is not None:
            series.set_y_values(self.collect_num_values(values, dmlChart.is_chart_ex))

        # After adding a series, an existing embedded/linked XLSX document does not contain the added data, so it is
        # removed, and MS Word generates a new embedded file that includes the entire chart data.
        chart_space = self._ChartSeriesCollection__chart_series_source.destination_chart.chart_space
        chart_space.remove_external_data_linkage()

        plot_area = chart_space.chart_format.plot_area
        plot_area.add_series(series)

        if series.series_type == ChartSeriesType.Pareto:
            ChartSeriesCollection.add_pareto_line_series(dmlChart, series)

        return series

    def apply_style(self, series: ChartSeries) -> ChartSeries:
        self._ChartSeriesCollection__chart_series_source.destination_chart.chart_space.apply_chart_style(series)
        return series

    @staticmethod
    def collect_date_values(dates: list[datetime.datetime], asMultiLevelChartValue: bool) -> DmlChartValueCollection:
        return ChartSeriesCollection_partial_part_1.collect_num_values(
            ChartSeriesCollection_partial_part_1.to_word_numeric_date_array(dates),
            asMultiLevelChartValue,
            ChartNumberFormat.DefaultDateFormatCode)

    @staticmethod
    def collect_multilevel_values(values: list[ChartMultilevelValue]) -> DmlChartValueCollection:
        dml_chart_values = DmlChartValueCollection(DmlChartValueType.MultiLvlString)

        level_count = ChartSeriesCollection_partial_part_1.get_level_count(values)
        dml_chart_values.set_value_count_for_all_levels(len(values), level_count)

        i = 0
        for multilevel_value in values:
            value = DmlChartMultiLvlStrValue(i)
            i += 1

            if level_count == 3:
                value.levels.append(multilevel_value.level_3)
            if level_count >= 2:
                value.levels.append(multilevel_value.level_2)
            value.levels.append(multilevel_value.level_1)

            dml_chart_values.add(value)

        return dml_chart_values

    @overload
    @staticmethod
    def collect_num_values(values: list[float], asMultiLevelChartValue: bool, /) -> DmlChartValueCollection: ...
    @overload
    @staticmethod
    def collect_num_values(values: list[float], asMultiLevelChartValue: bool, formatCode: str, /) -> DmlChartValueCollection: ...
    @staticmethod
    def collect_num_values(values: list[float], asMultiLevelChartValue: bool, formatCode: str = ..., /) -> DmlChartValueCollection:
        if formatCode is ...:
            formatCode = ChartNumberFormat.GeneralFormatCode

        i = 0
        dml_chart_values = DmlChartValueCollection(
            DmlChartValueType.MultiLvlNumeric if asMultiLevelChartValue else DmlChartValueType.Numeric)

        dml_chart_values.format_code = formatCode

        for value in values:
            # A NaN value is an empty value in chart data, so it is not added to the value collection.
            if not math.isnan(value):
                if asMultiLevelChartValue:
                    chart_value = DmlChartMultiLvlNumValue(i, None)
                    chart_value.levels.append(value)
                    dml_chart_values.add(chart_value)
                else:
                    dml_chart_values.add(DmlChartNumValue(i, value))

            i += 1

        dml_chart_values.value_count = len(values)
        return dml_chart_values

    @staticmethod
    def collect_string_values(categories: list[str], asMultiLevelChartValue: bool) -> DmlChartValueCollection:
        i = 0
        dml_chart_values = DmlChartValueCollection(
            DmlChartValueType.MultiLvlString if asMultiLevelChartValue else DmlChartValueType.String)

        for category in categories:
            if asMultiLevelChartValue:
                chart_value = DmlChartMultiLvlStrValue(i)
                chart_value.levels.append(category)
                dml_chart_values.add(chart_value)
            else:
                dml_chart_values.add(DmlChartStrValue(i, category))

            i += 1

        dml_chart_values.value_count = len(categories)
        return dml_chart_values

    @property
    def count(self) -> int:
        return len(self.series)

    @property
    def destination_chart(self) -> DmlChart:
        return self._ChartSeriesCollection__chart_series_source.destination_chart

    @staticmethod
    def fill_sub_total_indexes(series: ChartSeries, isSubtotal: list[bool]) -> None:
        sub_totals = []
        for i in range(len(isSubtotal)):
            if isSubtotal[i]:
                sub_totals.append(i)
        series.layout_pr.sub_totals = sub_totals

    @staticmethod
    def generate_array_of_na_n(length: int) -> list[float]:
        data = [math.nan] * length
        return data

    def get_enumerator(self) -> Iterator[ChartSeries]:
        return iter(self.series)

    def __iter__(self):
        return iter(self.get_enumerator())

    @staticmethod
    def get_level_count(values: list[ChartMultilevelValue]) -> int:
        level_count = 1

        for multilevel_value in values:
            if stringutil.has_chars(multilevel_value.level_3):
                return 3

            if stringutil.has_chars(multilevel_value.level_2):
                level_count = 2

        return level_count

    @property
    def series(self) -> list[ChartSeries]:
        return self._ChartSeriesCollection__chart_series_source.series_list

    @staticmethod
    def to_word_numeric_date_array(dates: list[datetime.datetime]) -> list[float]:
        doubles = [0.0] * len(dates)

        for i in range(len(dates)):
            doubles[i] = dmlchartutil.get_double_from_date(dates[i])

        return doubles

    def __getitem__(self, index: int) -> ChartSeries:
        series = self.series
        if not (0 <= index < len(series)):
            raise ArgumentOutOfRangeException(
                "index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        return series[index]


from inspect import getattr_static as _static

ChartSeriesCollection_partial_part_1.add = _api.keywords(_static(ChartSeriesCollection_partial_part_1, 'add'), False, [['seriesName', 'categories', 'values'], ['seriesName', 'categories', 'values', 'isSubtotal'], ['seriesName', 'xValues', 'yValues'], ['seriesName', 'dates', 'values'], ['seriesName', 'xValues', 'yValues', 'bubbleSizes'], ['seriesName', 'categories', 'values'], ['seriesName', 'xValues'], ['dmlChart', 'seriesName', 'categories', 'values'], ['dmlChart', 'seriesName', 'xValues', 'yValues'], ['dmlChart', 'seriesName', 'dates', 'values'], ['dmlChart', 'seriesName', 'xValues', 'yValues', 'bubbleSizes'], ['dmlChart', 'seriesName', 'categories', 'values'], ['dmlChart', 'seriesName', 'xValues'], ['dmlChart', 'seriesName', 'categories', 'yValues', 'isSubtotal']])
