from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssMsoBidiFontSizePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "mso-bidi-font-size",
            True,
            None,
            CssValueFilter.NonNegativeLength,
        )