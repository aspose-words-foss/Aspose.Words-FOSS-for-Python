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


class CssMaxHeightPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # <length> | <percentage> | none
        # Note that this property also accepts unitless lengths in the Quirks mode.
        super().__init__(
            "max-height",
            False,
            CssValue.none(),
            CssValueFilter.any_of(
                CssValueFilter.NonNegativeQuirkyLength,
                CssValueFilter.NonNegativePercentage,
                CssValueFilter.value(CssValue.none()),
            ),
        )
        # Empty constructor.