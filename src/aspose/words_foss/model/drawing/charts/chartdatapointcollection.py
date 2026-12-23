from __future__ import annotations

from typing import Iterator, TYPE_CHECKING

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartdatapoint import ChartDataPoint
    from aspose.words_foss.model.drawing.charts.core.chartserieshelper import ChartSeriesHelper
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    ChartDataPoint = _lazy_import(globals(), 'ChartDataPoint', 'aspose.words_foss.model.drawing.charts.chartdatapoint', 'ChartDataPoint')
    ChartSeriesHelper = _lazy_import(globals(), 'ChartSeriesHelper', 'aspose.words_foss.model.drawing.charts.core.chartserieshelper', 'ChartSeriesHelper')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries


class ChartDataPointCollection:
    def __init__(self, series: ChartSeries) -> None:
        self.__data_points: IntToObjDictionary[ChartDataPoint] = IntToObjDictionary()
        self.__series: ChartSeries = series

    def add_data_point(self, dpt: ChartDataPoint) -> None:
        self.__data_points.add(dpt.index, dpt)
        dpt.set_parent(self.__series.default_data_point)

    def clear_format(self) -> None:
        # Do not clear the collection: let's keep currently stored data point objects.
        for point in self.materialized_data_points:
            point.clear_format()

    def clone(self) -> ChartDataPointCollection:
        lhs = ChartDataPointCollection(self.__series)

        for point in self.materialized_data_points:
            if not point.has_non_default_formatting:
                continue

            cloned = point.clone()
            lhs.add_data_point(cloned)

        return lhs

    def copy_format(self, sourceIndex: int, destinationIndex: int) -> None:
        # The upper bounds of the indexes are currently not checked because we cannot calculate data point count
        # exactly for some chart types of MS Word 2016 (the same behavior as in the 'this' property).
        argumentutil.check_non_negative(sourceIndex, "sourceIndex")
        argumentutil.check_non_negative(destinationIndex, "destinationIndex")

        if sourceIndex == destinationIndex:
            return

        self[destinationIndex].copy_format_from(self[sourceIndex])

    @property
    def count(self) -> int:
        helper = ChartSeriesHelper(self.__series)
        point_count = helper.get_data_point_count()

        # Count points with indexes larger than the last point index possible to display.
        # Calculate only points with non-default formatting.
        return point_count + len(self.get_data_point_indexes_from(point_count))

    def get_data_point_indexes_from(self, labelIndex: int) -> list[int]:
        result: list[int] = []

        for data_point in self.__data_points.values:
            index = data_point.index
            if index < labelIndex:
                continue

            if data_point.has_non_default_formatting:
                result.append(index)

        result.sort()

        return result

    def get_enumerator(self) -> Iterator[ChartDataPoint]:
        return ChartDataPointCollection.Enumerator(self)

    def __iter__(self) -> Iterator[ChartDataPoint]:
        return iter(self.get_enumerator())

    @property
    def has_custom_data_points(self) -> bool:
        for point in self.materialized_data_points:
            if point.has_non_default_formatting:
                return True

        return False

    def has_default_format(self, dataPointIndex: int) -> bool:
        point = self.__data_points[dataPointIndex]
        return (point is None) or not point.has_non_default_formatting

    @property
    def has_items(self) -> bool:
        return self.__data_points.count > 0

    def insert(self, index: int) -> None:
        if self.__data_points.count == 0:
            return

        data_points = IntToObjDictionary(self.__data_points.count)

        for data_point in self.__data_points.values:
            if data_point.index >= index:
                data_point.index += 1

            data_points.add(data_point.index, data_point)

        self.__data_points = data_points

    def materialize_item(self, index: int) -> ChartDataPoint:
        # The index is not compared with Count now since we cannot calculate Count exactly for some chart types
        # of MS Word 2016.
        if index < 0:
            raise ArgumentOutOfRangeException("index")

        point = self.__data_points[index]
        if point is None:
            point = ChartDataPoint(self.__series.chart)
            point.index = index

            self.add_data_point(point)

        return point

    @property
    def materialized_data_points(self) -> list[ChartDataPoint]:
        return self.__data_points.values

    def remove(self, index: int) -> None:
        if self.__data_points.count == 0:
            return

        data_points = IntToObjDictionary(self.__data_points.count)

        for data_point in self.__data_points.values:
            if data_point.index == index:
                continue

            if data_point.index > index:
                data_point.index -= 1

            data_points.add(data_point.index, data_point)

        self.__data_points = data_points

    @property
    def series(self) -> ChartSeries:
        return self.__series

    def set_series(self, series: ChartSeries) -> None:
        self.__series = series

        for point in self.materialized_data_points:
            point.set_chart(series.chart)

    @staticmethod
    def supports_invert_if_negative(chartType: DmlChartType) -> bool:
        return chartType in (
            DmlChartType.BubbleChart,
            DmlChartType.BarChart,
            DmlChartType.Bar3DChart,
        )

    def __getitem__(self, index: int) -> ChartDataPoint:
        return self.materialize_item(index)

    class Enumerator:
        def __init__(self, collection: ChartDataPointCollection) -> None:
            helper = ChartSeriesHelper(collection._ChartDataPointCollection__series)
            self.__collection: ChartDataPointCollection = collection
            self.__point_count: int = helper.get_data_point_count()
            self.__extra_data_point_indexes: list[int] | None = None
            self.__current_index: int = -1

        @property
        def current(self) -> object | ChartDataPoint:
            return self.__collection[self.__current_index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__collection._ChartDataPointCollection__series is None:
                return False

            if self.__current_index < self.__point_count - 1:
                self.__current_index += 1
                return True

            if self.__extra_data_point_indexes is None:  # Lazy initialization.
                self.__extra_data_point_indexes = self.__collection.get_data_point_indexes_from(self.__point_count)

            # The extra indexes are almost always empty: just enumerate through the list.
            for index in self.__extra_data_point_indexes:
                if self.__current_index < index:
                    self.__current_index = index
                    return True

            return False

        def reset(self) -> None:
            self.__current_index = -1

        def __iter__(self) -> Enumerator:
            return self

        def __next__(self) -> ChartDataPoint:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

ChartDataPointCollection.copy_format = _api.keywords(_static(ChartDataPointCollection, 'copy_format'), False, [['sourceIndex', 'destinationIndex']])
ChartDataPointCollection.has_default_format = _api.keywords(_static(ChartDataPointCollection, 'has_default_format'), False, [['dataPointIndex']])
