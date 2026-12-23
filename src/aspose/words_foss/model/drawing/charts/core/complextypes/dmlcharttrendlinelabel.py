from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
else:
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')


class DmlChartTrendlineLabel(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__layout: DmlChartManualLayout = None
        self.__num_fmt: DmlChartNumFormat = None
        self.__sp_pr: DmlChartSpPr = None
        self.__tx: DmlChartTx = None
        self.__tx_pr: DmlChartTxPr = None

    def clone(self) -> DmlChartTrendlineLabel:
        lhs = copy.copy(self)
        if self.__layout is not None:
            lhs.__layout = self.__layout.clone()

        if self.__num_fmt is not None:
            lhs.__num_fmt = self.__num_fmt.clone()

        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__tx is not None:
            lhs.__tx = self.__tx.clone()

        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def has_layout(self) -> bool:
        return self.layout is not None

    @property
    def is_position_changed(self) -> bool:
        return self.has_layout and (self.layout.is_x_set or self.layout.is_y_set)

    @property
    def is_size_changed(self) -> bool:
        return self.has_layout and (self.layout.is_width_set or self.layout.is_height_set)

    @property
    def layout(self) -> DmlChartManualLayout:
        return self.__layout

    @layout.setter
    def layout(self, value: DmlChartManualLayout) -> None:
        self.__layout = value

    @property
    def num_fmt(self) -> DmlChartNumFormat:
        return self.__num_fmt

    @num_fmt.setter
    def num_fmt(self, value: DmlChartNumFormat) -> None:
        self.__num_fmt = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def tx(self) -> DmlChartTx:
        return self.__tx

    @tx.setter
    def tx(self, value: DmlChartTx) -> None:
        self.__tx = value

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()

        return self.__tx_pr