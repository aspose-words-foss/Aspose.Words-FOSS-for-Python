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


class CssBaseLineShiftPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        CssIndividualSimplePropertyDef.__init__(
            self,
            "baseline-shift",
            False,
            CssValue.zero(),
            CssValueFilter.any_of(
                CssValueFilter.Number,
                CssValueFilter.Length,
                CssValueFilter.Percentage,
                CssValueFilter.values(CssValue.sub(), CssValue.super()),
            ),
        )