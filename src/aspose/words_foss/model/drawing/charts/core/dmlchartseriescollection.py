from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
else:
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')


class DmlChartSeriesCollection:
    def __init__(self, dmlChart: 'DmlChart') -> None:
        self.__dml_chart: 'DmlChart' = dmlChart

    def add(self, series: 'ChartSeries') -> None:
        self.add_for_load(series)

        entries = self.legend_entries
        if entries is not None:
            entries.insert_series_legend_entries(series)

    def add_for_load(self, series: 'ChartSeries') -> None:
        self.series_list.append(series)
        self.__dml_chart.update_series_type()

    def clear(self) -> None:
        entries = self.legend_entries
        if entries is not None:
            entries.clear()

        self.series_list.clear()

    @property
    def count(self) -> int:
        return len(self.series_list)

    def get_enumerator(self) -> Iterator['ChartSeries']:
        return iter(self.series_list)

    def __iter__(self) -> Iterator['ChartSeries']:
        return iter(self.get_enumerator())

    def index_of(self, series: 'ChartSeries') -> int:
        try:
            return self.series_list.index(series)
        except ValueError:
            return -1

    @property
    def legend_entries(self) -> 'ChartLegendEntryCollection':
        chart_format = self.__dml_chart.plot_area.parent_chart_format
        if chart_format.legend is None:
            return None
        return chart_format.legend.legend_entries

    def remove(self, series: 'ChartSeries') -> None:
        index = self.index_of(series)
        self.remove_at(index)

    def remove_at(self, index: int) -> None:
        items = self.series_list
        if not 0 <= index < len(items):
            from dotnet.exceptions import ArgumentOutOfRangeException
            raise ArgumentOutOfRangeException()
        series = items[index]

        entries = self.legend_entries
        if entries is not None:
            entries.remove_series_legend_entries(series)

        self.__dml_chart.remove_series_data(series.data_id)

        items.pop(index)

    @property
    def series_list(self) -> list['ChartSeries']:
        return self.__dml_chart.chart_pr.get_property(DmlChartAttrs.Series)

    def __getitem__(self, index: int) -> 'ChartSeries':
        items = self.series_list
        if not 0 <= index < len(items):
            from dotnet.exceptions import ArgumentOutOfRangeException
            raise ArgumentOutOfRangeException()
        return items[index]