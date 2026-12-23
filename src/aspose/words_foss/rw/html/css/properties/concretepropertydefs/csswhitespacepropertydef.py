from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssWhiteSpacePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # normal | pre | nowrap | pre-wrap | pre-line
        super().__init__(
            "white-space",
            True,
            CssValue.normal(),
            CssValueFilter.values(
                CssValue.normal(),
                CssValue.pre(),
                CssValue.nowrap(),
                CssValue.pre_wrap(),
                CssValue.pre_line(),
            ),
        )
        # Empty constructor.

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        cellFormat.wrap_text = not propertyValue.first_value.equals(CssValue.nowrap())