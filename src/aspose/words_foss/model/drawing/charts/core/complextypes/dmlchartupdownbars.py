from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
else:
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')


class DmlChartUpDownBars(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__gap_width: int = 150
        self.__up_bars: DmlChartSpPr = None
        self.__has_up_bars: bool = False
        self.__down_bars: DmlChartSpPr = None
        self.__has_down_bars: bool = False
        self.__is_visible: bool = False

    def clone(self) -> DmlChartUpDownBars:
        lhs = copy.copy(self)

        if self.__up_bars is not None:
            lhs.__up_bars = self.__up_bars.clone()

        if self.__down_bars is not None:
            lhs.__down_bars = self.__down_bars.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def down_bars(self) -> DmlChartSpPr:
        if self.__down_bars is None:
            self.__down_bars = DmlChartSpPr()

        return self.__down_bars

    @property
    def gap_width(self) -> int:
        return self.__gap_width

    @gap_width.setter
    def gap_width(self, value: int) -> None:
        if 0 <= value <= 500:
            self.__gap_width = value

    @property
    def has_down_bars(self) -> bool:
        return self.__has_down_bars

    @has_down_bars.setter
    def has_down_bars(self, value: bool) -> None:
        self.__has_down_bars = value

    @property
    def has_up_bars(self) -> bool:
        return self.__has_up_bars

    @has_up_bars.setter
    def has_up_bars(self, value: bool) -> None:
        self.__has_up_bars = value

    @property
    def is_empty(self) -> bool:
        return not self.has_up_bars and not self.has_down_bars

    @property
    def is_visible(self) -> bool:
        return self.__is_visible

    @is_visible.setter
    def is_visible(self, value: bool) -> None:
        self.__is_visible = value

    @property
    def up_bars(self) -> DmlChartSpPr:
        if self.__up_bars is None:
            self.__up_bars = DmlChartSpPr()

        return self.__up_bars