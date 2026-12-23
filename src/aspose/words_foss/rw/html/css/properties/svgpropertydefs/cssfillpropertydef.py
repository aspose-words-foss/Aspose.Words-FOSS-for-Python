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


class CssFillPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # none | currentColor | <color> [<icccolor>] | <funciri> [none | currentColor | <color> [<icccolor>]]
        # Identifiers are included here for named colors (green, black, etc).
        super().__init__(
            "fill",
            True,
            CssValue.black(),
            CssValueFilter.any_of(
                CssValueFilter.Color,
                CssValueFilter.Identifier,
                CssValueFilter.Uri,
            ),
        )