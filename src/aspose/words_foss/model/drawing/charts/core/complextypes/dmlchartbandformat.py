from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr


class DmlChartBandFormat:
    def __init__(self, index: int, spPr: DmlChartSpPr) -> None:
        self.__index = index
        self.__sp_pr = spPr

    def clone(self) -> DmlChartBandFormat:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()
        return lhs

    @property
    def index(self) -> int:
        return self.__index

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.__sp_pr