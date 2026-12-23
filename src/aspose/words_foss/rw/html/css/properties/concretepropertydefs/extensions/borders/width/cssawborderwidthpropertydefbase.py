from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssAWBorderWidthPropertyDefBase(CssIndividualSimplePropertyDef):
    def __init__(self, name: str) -> None:
        # Empty constructor. Everything is set up by the base class.
        super().__init__(name, False, None, CssValueFilter.NonNegativeLength)