from __future__ import annotations

from functools import cmp_to_key
from typing import TYPE_CHECKING, Iterator

from dotnet.collections import IComparer
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartlegendentry import ChartLegendEntry
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    ChartLegendEntry = _lazy_import(globals(), 'ChartLegendEntry', 'aspose.words_foss.model.drawing.charts.chartlegendentry', 'ChartLegendEntry')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat


class ChartLegendEntryCollection:
    def __init__(self, chartFormat: DmlChartFormat) -> None:
        self.__legend_entries = IntToObjDictionary()
        self.__chart_format = chartFormat

    def add_entry(self, entry: ChartLegendEntry) -> None:
        # Overwrite any entry already stored at this index.
        self.__legend_entries.remove(entry.index)
        self.__legend_entries.add(entry.index, entry)
        entry.set_parent_dml_chart_format(self.__chart_format)

    def clear(self) -> None:
        self.__legend_entries.clear()

    def clone(self, chartFormat: DmlChartFormat) -> ChartLegendEntryCollection:
        lhs = ChartLegendEntryCollection(chartFormat)

        if self.__legend_entries.count == 0:
            return lhs

        for value in self.__legend_entries.values:
            lhs.__legend_entries.add(value.index, value.clone())

        return lhs

    @property
    def count(self) -> int:
        if self.__chart_format is None:
            return self.__legend_entries.count

        count = 0
        for chart in self.__chart_format.plot_area.charts:
            for series in chart.series:
                # Trendlines and the series itself.
                count += len(series.trendlines) + 1

        return count

    def get_entry(self, index: int) -> ChartLegendEntry:
        return self.__legend_entries[index]

    def get_enumerator(self) -> Iterator[ChartLegendEntry]:
        return ChartLegendEntryCollection.Enumerator(self)

    def __iter__(self) -> Iterator[ChartLegendEntry]:
        return iter(self.get_enumerator())

    def get_legend_entry_indexes(self, series: ChartSeries) -> ChartLegendEntryCollection.LegendEntryIndexes:
        # Series legend entries are located before trendline legend entries.

        indexes = ChartLegendEntryCollection.LegendEntryIndexes()
        series_count = 0
        trendline_count = 0

        for chart in self.__chart_format.plot_area.charts:
            for current_series in chart.series:
                if current_series is series:
                    indexes.series_index = series_count
                    indexes.first_trendline_index = trendline_count

                series_count += 1
                trendline_count += len(current_series.trendlines)

        if len(series.trendlines) > 0:
            indexes.first_trendline_index = indexes.first_trendline_index + series_count
        else:
            indexes.first_trendline_index = -1

        return indexes

    def get_series_legend_entry(self, series: ChartSeries) -> ChartLegendEntry:
        indexes = self.get_legend_entry_indexes(series)
        return self[indexes.series_index]

    def insert_series_legend_entries(self, series: ChartSeries) -> None:
        indexes = self.get_legend_entry_indexes(series)

        series_insert_index = indexes.series_index
        # indexes.first_trendline_index includes the inserted series: decrease.
        if indexes.first_trendline_index >= 0:
            trendlines_insert_index = indexes.first_trendline_index - 1
        else:
            trendlines_insert_index = -1
        series_trendline_count = len(series.trendlines)

        sorted_entries = list(self.__legend_entries.values)
        comparer = ChartLegendEntryCollection.ChartLegendEntryComparerByIndex(True)
        sorted_entries.sort(key=cmp_to_key(comparer.compare))

        for entry in sorted_entries:
            index = entry.index
            if index < series_insert_index:
                break

            new_index = index + 1
            if trendlines_insert_index >= 0 and index >= trendlines_insert_index:
                new_index += series_trendline_count

            self.__legend_entries.remove(index)
            entry.index = new_index
            self.__legend_entries.add(new_index, entry)

    @property
    def materialized_legend_entries(self) -> list[ChartLegendEntry]:
        return self.__legend_entries.values

    def remove_series_legend_entries(self, series: ChartSeries) -> None:
        indexes = self.get_legend_entry_indexes(series)
        series_trendline_count = len(series.trendlines)

        sorted_entries = list(self.__legend_entries.values)
        comparer = ChartLegendEntryCollection.ChartLegendEntryComparerByIndex(False)
        sorted_entries.sort(key=cmp_to_key(comparer.compare))

        for entry in sorted_entries:
            index = entry.index
            if index < indexes.series_index:
                continue

            self.__legend_entries.remove(index)

            if (index == indexes.series_index or
                    (indexes.first_trendline_index >= 0 and
                     index >= indexes.first_trendline_index and
                     index < indexes.first_trendline_index + series_trendline_count)):
                continue

            new_index = index - 1
            if indexes.first_trendline_index >= 0 and index > indexes.first_trendline_index:
                new_index -= series_trendline_count

            entry.index = new_index
            self.__legend_entries.add(new_index, entry)

    def __getitem__(self, index: int) -> ChartLegendEntry:
        if index < 0 or index >= self.count:
            raise ArgumentOutOfRangeException("index")

        if not self.__legend_entries.contains_key(index):
            entry = ChartLegendEntry()
            entry.index = index

            self.add_entry(entry)

        return self.__legend_entries[index]

    class ChartLegendEntryComparerByIndex(IComparer):
        def __init__(self, isDescending: bool) -> None:
            self.__is_descending = isDescending

        def compare(self, x: ChartLegendEntry, y: ChartLegendEntry) -> int:
            sign = -1 if self.__is_descending else 1

            if x is None:
                return 0 if y is None else -sign

            if y is None:
                return sign

            x_index = x.index
            y_index = y.index
            return sign * ((x_index > y_index) - (x_index < y_index))

    class Enumerator:
        def __init__(self, collection: ChartLegendEntryCollection) -> None:
            self.__collection = collection
            self.__count = collection.count
            self.__current_index = -1

        @property
        def current(self) -> object | ChartLegendEntry:
            return self.__collection[self.__current_index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            self.__current_index += 1
            return self.__current_index < self.__count

        def reset(self) -> None:
            self.__current_index = -1

        def __iter__(self) -> Enumerator:
            return self

        def __next__(self) -> ChartLegendEntry:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class LegendEntryIndexes:
        def __init__(self) -> None:
            self.__series_index = -1
            self.__first_trendline_index = -1

        @property
        def first_trendline_index(self) -> int:
            return self.__first_trendline_index

        @first_trendline_index.setter
        def first_trendline_index(self, value: int) -> None:
            self.__first_trendline_index = value

        @property
        def series_index(self) -> int:
            return self.__series_index

        @series_index.setter
        def series_index(self, value: int) -> None:
            self.__series_index = value


from inspect import getattr_static as _static

ChartLegendEntryCollection.__init__ = _api.keywords(_static(ChartLegendEntryCollection, '__init__'), False, [['chartFormat']])
