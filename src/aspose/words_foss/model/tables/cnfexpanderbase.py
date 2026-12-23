from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
else:
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')


class CnfExpanderBase(ABC):
    def __init__(self) -> None:
        self._mother: TableFormattingExpander | None = None
        self._dst_attrs: AttrCollection | None = None

    @abstractmethod
    def do_expand(self, type: TableStyleOverrideType) -> None:
        raise NotImplementedError

    def expand(self, mother: TableFormattingExpander, dstAttrs: AttrCollection) -> None:
        self._mother = mother
        self._dst_attrs = dstAttrs

        # 1. Banded rows
        if self._mother.is_row_band_now:
            self.do_expand(self._mother.row_band_now)

        # 2. Banded cols
        if self._mother.is_col_band_now:
            self.do_expand(self._mother.col_band_now)

        # 3. First/last col
        if self._mother.is_first_col_now:
            self.do_expand(TableStyleOverrideType.FirstColumn)

        if self._mother.is_last_col_now:
            self.do_expand(TableStyleOverrideType.LastColumn)

        # 4. First/last row
        if self._mother.is_first_row_now:
            self.do_expand(TableStyleOverrideType.FirstRow)

        if self._mother.is_last_row_now:
            self.do_expand(TableStyleOverrideType.LastRow)

        # 5. Corner cells.
        if self._mother.is_nw_cell_now:
            self.do_expand(TableStyleOverrideType.TopLeftCell)

        if self._mother.is_ne_cell_now:
            self.do_expand(TableStyleOverrideType.TopRightCell)

        if self._mother.is_sw_cell_now:
            self.do_expand(TableStyleOverrideType.BottomLeftCell)

        if self._mother.is_se_cell_now:
            self.do_expand(TableStyleOverrideType.BottomRightCell)