from __future__ import annotations
from aspose.words_foss.model.tables.cnfexpanderbase import CnfExpanderBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType


class CnfExpanderParaPr(CnfExpanderBase):
    def do_expand(self, type: TableStyleOverrideType) -> None:
        conditional_style = self._mother.get_conditional_style(type)
        if conditional_style is not None and conditional_style.has_paragraph_formatting:
            conditional_style.para_pr.expand_to(self._dst_attrs)