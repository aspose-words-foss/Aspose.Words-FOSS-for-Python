from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr


class DmlChartFormatOverride(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__sp_pr: DmlChartSpPr | None = None
        self.__index: int = 0

    def clone(self) -> DmlChartFormatOverride:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.__sp_pr

    @sp_pr.setter
    def sp_pr(self, value: DmlChartSpPr) -> None:
        self.__sp_pr = value