from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssMsoAnsiFontWeightPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # normal | bold | bolder | lighter | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900
        super().__init__(
            "mso-ansi-font-weight",
            True,
            CssValue.normal(),
            CssValueFilter.values(
                CssValue.normal(),
                CssValue.bold(),
                CssValue.bolder(),
                CssValue.lighter(),
                CssNumberValue(100),
                CssNumberValue(200),
                CssNumberValue(300),
                CssNumberValue(400),
                CssNumberValue(500),
                CssNumberValue(600),
                CssNumberValue(700),
                CssNumberValue(800),
                CssNumberValue(900),
            ),
        )
        # Empty constructor.