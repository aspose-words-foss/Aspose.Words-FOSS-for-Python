from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr


class IChartItemTextProperties(ABC):
    @property
    @abstractmethod
    def collection_tx_pr(self) -> DmlChartTxPr:
        raise NotImplementedError

    @abstractmethod
    def fetch_special_default_run_property_value(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def generate_item_text(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_relative_property_value(self, key: int, value: object) -> object:
        raise NotImplementedError

    @property
    @abstractmethod
    def item_sp_pr(self) -> DmlChartSpPr:
        raise NotImplementedError

    @property
    @abstractmethod
    def item_tx(self) -> DmlChartTx:
        raise NotImplementedError

    @property
    @abstractmethod
    def item_tx_pr(self) -> DmlChartTxPr:
        raise NotImplementedError

    @item_tx_pr.setter
    @abstractmethod
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        raise NotImplementedError