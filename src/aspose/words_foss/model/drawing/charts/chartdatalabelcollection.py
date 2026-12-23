from __future__ import annotations
from aspose.words_foss.model.drawing.charts.chartdatalabelcollection_partial_part_1 import ChartDataLabelCollection_partial_part_1
from aspose.words_foss.model.drawing.charts.chartdatalabelcollection_partial_part_2 import ChartDataLabelCollection_partial_part_2

from typing import Iterator

from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.charts.core.inumberformatprovider import INumberFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.chartserieshelper import ChartSeriesHelper
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from dotnet.collections import SortedList
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    ChartDataLabel = _lazy_import(globals(), 'ChartDataLabel', 'aspose.words_foss.model.drawing.charts.chartdatalabel', 'ChartDataLabel')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartSeriesHelper = _lazy_import(globals(), 'ChartSeriesHelper', 'aspose.words_foss.model.drawing.charts.core.chartserieshelper', 'ChartSeriesHelper')
    DmlChartDataLabelPr = _lazy_import(globals(), 'DmlChartDataLabelPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr', 'DmlChartDataLabelPr')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ChartDataLabelCollection(ChartDataLabelCollection_partial_part_1, ChartDataLabelCollection_partial_part_2, INumberFormatProvider, IChartFormatSource):
    __non_inherited_properties: list[DmlChartDataLabelAttrs] = [
        DmlChartDataLabelAttrs.ShowSerName,
        DmlChartDataLabelAttrs.ShowBubbleSize,
        DmlChartDataLabelAttrs.ShowCatName,
        DmlChartDataLabelAttrs.ShowLegendKey,
        DmlChartDataLabelAttrs.ShowPercent,
        DmlChartDataLabelAttrs.ShowVal,
        DmlChartDataLabelAttrs.DLblPos,
    ]
    __properties_with_version_dependent_defaults: list[DmlChartDataLabelAttrs] = [
        DmlChartDataLabelAttrs.ShowSerName,
        DmlChartDataLabelAttrs.ShowBubbleSize,
        DmlChartDataLabelAttrs.ShowCatName,
        DmlChartDataLabelAttrs.ShowLegendKey,
        DmlChartDataLabelAttrs.ShowPercent,
        DmlChartDataLabelAttrs.ShowVal,
    ]

    class Enumerator:
        def __init__(self, collection: ChartDataLabelCollection) -> None:
            helper = ChartSeriesHelper(collection._ChartDataLabelCollection__series)
            self.__collection: ChartDataLabelCollection = collection
            self.__label_indexes: IntList = helper.get_label_indexes_determined_by_data()
            if self.__label_indexes is not None:
                last = self.__label_indexes.count - 1
                if not 0 <= last < self.__label_indexes.count:
                    raise ArgumentOutOfRangeException("index")
                last_used = self.__label_indexes[last]
            else:
                last_used = helper.get_data_label_count().count - 1
            self.__last_used_index: int = last_used
            self.__current_index: int = -1

        @property
        def current(self) -> object | ChartDataLabel:
            return self.__collection[self.__current_index]

        def __iter__(self):
            return self

        def __next__(self):
            if self.move_next():
                return self.current
            raise StopIteration

        def dispose(self) -> None:
            pass

        def move_next(self) -> bool:
            collection = self.__collection
            if collection._ChartDataLabelCollection__series is None:
                return False
            if not collection._ChartDataLabelCollection__series.has_data_labels:
                return False

            self.__current_index += 1

            if self.__label_indexes is not None:
                while (self.__current_index <= self.__last_used_index
                       and self.__label_indexes.binary_search(self.__current_index) < 0
                       and not collection.has_non_default_item_formatting(self.__current_index)):
                    self.__current_index += 1

            if self.__current_index <= self.__last_used_index:
                return True

            data_labels = collection._ChartDataLabelCollection__data_labels
            max_existing_index = data_labels.keys[data_labels.count - 1] if data_labels.count > 0 else -1
            while self.__current_index <= max_existing_index:
                if collection.has_non_default_item_formatting(self.__current_index):
                    return True
                self.__current_index += 1

            return False

        def reset(self) -> None:
            self.__current_index = -1

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    def __init__(self, chart: DmlChart, series: ChartSeries) -> None:
        self.__chart: DmlChart = chart
        self.__series: ChartSeries = series
        self.__label_pr: DmlChartDataLabelPr = DmlChartDataLabelPr(chart)
        self.__data_labels: SortedList[int, ChartDataLabel] = SortedList()
        self.__number_format: ChartNumberFormat = None
        self.__font: Font = None
        self.__format: ChartFormat = None
        self.__sp_pr: DmlChartSpPr = None

    def add_label(self, label: ChartDataLabel) -> None:
        self.__data_labels.add(label.index, label)

    @property
    def chart(self) -> DmlChart:
        return self.__chart

    def clone(self) -> ChartDataLabelCollection:
        lhs = ChartDataLabelCollection(self.__chart, self.__series)
        if self.label_pr is not None:
            lhs.label_pr = self.label_pr.clone()
        for label in self.materialized_data_labels:
            if label.has_non_default_formatting:
                cloned = label.clone()
                lhs.add_label(cloned)
        return lhs

    def contains(self, label: ChartDataLabel) -> bool:
        return label in self.__data_labels.values

    @property
    def count(self) -> int:
        helper = ChartSeriesHelper(self.__series)
        count_info = helper.get_data_label_count()
        return count_info.count + self.count_labels_from(count_info.last_used_index + 1)

    def count_labels_from(self, labelIndex: int) -> int:
        count = 0
        keys = self.__data_labels.keys
        values = self.__data_labels.values
        for i in range(len(keys) - 1, -1, -1):
            if keys[i] < labelIndex:
                break
            if values[i].has_non_default_formatting:
                count += 1
        return count

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    def get_enumerator(self) -> Iterator[ChartDataLabel]:
        return ChartDataLabelCollection.Enumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def has_items(self) -> bool:
        return self.__data_labels.count > 0

    def has_non_default_item_formatting(self, index: int) -> bool:
        label = dictionaryextension.get_value_or_null(self.__data_labels, index)
        return (label is not None) and label.has_non_default_formatting

    def insert(self, index: int) -> None:
        if self.__data_labels.count == 0:
            return
        data_labels = SortedList()
        for label in self.__data_labels.values:
            if label.index >= index:
                label.index += 1
            data_labels.add(label.index, label)
        self.__data_labels = data_labels

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_inherited(self) -> bool:
        return False

    @property
    def label_pr(self) -> DmlChartDataLabelPr:
        return self.__label_pr

    @label_pr.setter
    def label_pr(self, value: DmlChartDataLabelPr) -> None:
        self.__label_pr = value

    def materialize_item(self, index: int) -> ChartDataLabel:
        if index < 0 or (self.__series is not None and not self.__series.has_data_labels):
            raise ArgumentOutOfRangeException("index")

        label = dictionaryextension.get_value_or_null(self.__data_labels, index)
        if label is None:
            label = ChartDataLabel(self.__label_pr, self.__series)
            label.index = index
            self.add_label(label)

        return label

    def materialize_sp_pr(self) -> None:
        pass

    @property
    def materialized_data_labels(self) -> list[ChartDataLabel]:
        return self.__data_labels.values

    def remove(self, index: int) -> None:
        if self.__data_labels.count == 0:
            return
        data_labels = SortedList()
        for label in self.__data_labels.values:
            if label.index == index:
                continue
            if label.index > index:
                label.index -= 1
            data_labels.add(label.index, label)
        self.__data_labels = data_labels

    @property
    def series(self) -> ChartSeries:
        return self.__series

    def set_chart(self, chart: DmlChart, series: ChartSeries) -> None:
        self.__chart = chart
        self.__series = series
        for label in self.materialized_data_labels:
            label.set_series(series)

    def set_property(self, attr: DmlChartDataLabelAttrs, value: object) -> None:
        self.__label_pr.set_property(attr, value)
        if self.__series is not None:
            self.__series.set_has_data_labels(True)

    @property
    def show_bubble_size(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowBubbleSize))

    @show_bubble_size.setter
    def show_bubble_size(self, value: bool) -> None:
        if self.chart.is_bubble_chart:
            self.set_property(DmlChartDataLabelAttrs.ShowBubbleSize, value)
        else:
            self.__chart.warn(
                WarningType.MinorFormattingLoss,
                "ShowBubbleSize is not supported by this type of chart, value will not be set.",
            )

    @property
    def show_category_name(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowCatName))

    @show_category_name.setter
    def show_category_name(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowCatName, value)

    @property
    def show_legend_key(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowLegendKey))

    @show_legend_key.setter
    def show_legend_key(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowLegendKey, value)

    @property
    def show_percentage(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowPercent))

    @show_percentage.setter
    def show_percentage(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowPercent, value)

    @property
    def show_series_name(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowSerName))

    @show_series_name.setter
    def show_series_name(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowSerName, value)

    @property
    def show_value(self) -> bool:
        return bool(self.__label_pr.get_property(DmlChartDataLabelAttrs.ShowVal))

    @show_value.setter
    def show_value(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowVal, value)

    def __getitem__(self, index: int) -> ChartDataLabel:
        return self.materialize_item(index)
