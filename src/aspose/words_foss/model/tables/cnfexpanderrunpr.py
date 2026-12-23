from __future__ import annotations
from aspose.words_foss.model.tables.cnfexpanderbase import CnfExpanderBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType


class CnfExpanderRunPr(CnfExpanderBase):
    def do_expand(self, type: TableStyleOverrideType) -> None:
        conditional_style = self._mother.get_conditional_style(type)
        if (conditional_style is not None) and conditional_style.has_run_formatting:
            conditional_style.run_pr.expand_to(self._dst_attrs)

            conditional_style.run_pr.theme_color_inheritance_hack(self._dst_attrs)