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


class CssListStyleTypePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "list-style-type",
            True,
            CssValue.disc(),
            CssValueFilter.values(
                CssValue.disc(),
                CssValue.circle(),
                CssValue.square(),
                CssValue.decimal(),
                CssValue.decimal_leading_zero(),
                CssValue.lower_roman(),
                CssValue.upper_roman(),
                CssValue.lower_greek(),
                CssValue.lower_latin(),
                CssValue.upper_latin(),
                CssValue.armenian(),
                CssValue.georgian(),
                CssValue.arabic_indic(),  # WORDSNET-26977 Add support for "arabic-indic" list style.
                CssValue.lower_alpha(),
                CssValue.upper_alpha(),
                CssValue.none(),
            ),
        )