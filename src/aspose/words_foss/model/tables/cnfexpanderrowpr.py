from __future__ import annotations
from aspose.words_foss.model.tables.cnfexpanderbase import CnfExpanderBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType


class CnfExpanderRowPr(CnfExpanderBase):

    def do_expand(self, type: TableStyleOverrideType) -> None:
        conditional_style = self._mother.get_conditional_style(type)
        if conditional_style is None:
            return

        if conditional_style.has_table_formatting:
            conditional_style.table_pr.expand_to(self._dst_attrs)

        if conditional_style.has_row_formatting:
            conditional_style.row_pr.expand_to(self._dst_attrs)