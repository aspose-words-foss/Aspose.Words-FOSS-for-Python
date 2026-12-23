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


class CssPageBreakBeforePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "page-break-before",
            False,
            CssValue.auto(),
            CssValueFilter.values(
                CssValue.auto(),
                CssValue.always(),
                CssValue.avoid(),
                CssValue.left(),
                CssValue.right(),
            ),
        )