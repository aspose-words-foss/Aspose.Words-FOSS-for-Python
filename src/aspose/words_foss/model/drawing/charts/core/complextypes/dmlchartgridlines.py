from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
else:
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')


class DmlChartGridlines(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__sp_pr: DmlChartSpPr = DmlChartSpPr()

    def clone(self) -> DmlChartGridlines:
        lhs: DmlChartGridlines = copy.copy(self)

        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.__sp_pr