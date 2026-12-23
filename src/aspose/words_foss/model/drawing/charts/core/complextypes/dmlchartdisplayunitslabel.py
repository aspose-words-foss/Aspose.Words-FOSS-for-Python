from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder


class DmlChartDisplayUnitsLabel(DmlChartTitle):
    def __init__(self, chartTitleHolder: IDmlChartTitleHolder) -> None:
        super().__init__(chartTitleHolder)

    def clone(self) -> DmlChartTitle:
        lhs = copy.copy(self)
        self.copy_complex_properties_to(lhs)
        return lhs