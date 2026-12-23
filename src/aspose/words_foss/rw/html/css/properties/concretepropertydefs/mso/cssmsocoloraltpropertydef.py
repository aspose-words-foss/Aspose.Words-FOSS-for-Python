from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties import cssvaluefilter
else:
    cssvaluefilter = _lazy_import(globals(), 'cssvaluefilter', 'aspose.words_foss.rw.html.css.properties', 'cssvaluefilter')


class CssMsoColorAltPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__("mso-color-alt", True, None, cssvaluefilter.CssValueFilter.Color)