from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpictureoptions import DmlChartPictureOptions
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
else:
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')


class DmlChartSurface(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__picture_options = None
        self.__sp_pr = None
        self.__thickness = 0

    def clone(self) -> DmlChartSurface:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__picture_options is not None:
            lhs.__picture_options = self.__picture_options.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def picture_options(self) -> DmlChartPictureOptions:
        return self.__picture_options

    @picture_options.setter
    def picture_options(self, value: DmlChartPictureOptions) -> None:
        self.__picture_options = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def thickness(self) -> int:
        return self.__thickness

    @thickness.setter
    def thickness(self, value: int) -> None:
        self.__thickness = value