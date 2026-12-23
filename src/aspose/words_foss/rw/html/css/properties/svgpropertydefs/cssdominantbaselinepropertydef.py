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


class CssDominantBaseLinePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # auto | text-bottom | alphabetic | ideographic | middle | central | mathematical | hanging | text-top
        super().__init__(
            "dominant-baseline",
            True,
            CssValue.auto(),
            CssValueFilter.values(
                CssValue.auto(),
                CssValue.text_bottom(),
                CssValue.alphabetic(),
                CssValue.ideographic(),
                CssValue.middle(),
                CssValue.central(),
                CssValue.mathematical(),
                CssValue.hanging(),
                CssValue.text_top(),
            ),
        )