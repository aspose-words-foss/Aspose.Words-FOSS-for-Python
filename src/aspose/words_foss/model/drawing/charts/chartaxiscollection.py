from __future__ import annotations
from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class ChartAxisCollection:
    def __init__(self, chartSpace: DmlChartSpace) -> None:
        self.__chart_space: DmlChartSpace = chartSpace

    @property
    def axes(self) -> list[ChartAxis]:
        return self.__chart_space.chart_format.plot_area.axes

    @property
    def count(self) -> int:
        return len(self.axes)

    def get_enumerator(self) -> Iterator[ChartAxis]:
        return iter(self.axes)

    def __iter__(self) -> Iterator[ChartAxis]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> ChartAxis:
        axes = self.axes
        if not 0 <= index < len(axes):
            raise ArgumentOutOfRangeException()
        return axes[index]


from inspect import getattr_static as _static

ChartAxisCollection.__init__ = _api.keywords(_static(ChartAxisCollection, '__init__'), False, [['chartSpace']])
