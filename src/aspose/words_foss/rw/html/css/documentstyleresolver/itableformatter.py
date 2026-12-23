from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder


class ITableFormatter(ABC):
    @abstractmethod
    def to_table(self, table: Table, topCaptionCount: int, bottomCaptionCount: int, htmlTableFirstRowFirstCellLeftBorder: CssBorder, htmlTableFirstRowLastCellRightBorder: CssBorder) -> None:
        raise NotImplementedError