from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssStrokeWidthPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "stroke-width",
            True,
            CssNumberValue(1),
            # <percentage> | <length>
            # Note that this is a SVG property so it also accepts unitless lengths (numbers).
            CssValueFilter.any_of(
                CssValueFilter.Percentage,
                CssValueFilter.Number,
                CssValueFilter.Length,
            ),
        )