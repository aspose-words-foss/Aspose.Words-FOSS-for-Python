from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssDisplayPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # inline | block | list-item | run-in | inline-block | table | inline-table | table-row-group |
        # table-header-group | table-footer-group | table-row | table-column-group | table-column | table-cell |
        # table-caption | none
        super().__init__(
            "display",
            False,
            CssValue.inline(),
            CssValueFilter.values(
                CssValue.inline(),
                CssValue.block(),
                CssValue.list_item(),
                CssValue.run_in(),
                CssValue.inline_block(),
                CssValue.inline_table(),
                CssValue.table(),
                CssValue.table_row_group(),
                CssValue.table_header_group(),
                CssValue.table_footer_group(),
                CssValue.table_row(),
                CssValue.table_column_group(),
                CssValue.table_column(),
                CssValue.table_cell(),
                CssValue.table_caption(),
                CssValue.none(),
            ),
        )