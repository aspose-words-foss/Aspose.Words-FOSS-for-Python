from __future__ import annotations
import sys

from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.cssutil import length_to_point
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    length_to_point = _lazy_import(globals(), 'length_to_point', 'aspose.words_foss.rw.html.css.cssutil', 'length_to_point')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssMarginIndividualPropertyDefBase(CssIndividualSimplePropertyDef):
    def __init__(self, name: str) -> None:
        super().__init__(
            name,
            False,
            CssValue.zero(),
            CssValueFilter.any_of(
                CssValueFilter.value(CssValue.auto()),
                CssValueFilter.Percentage,
                CssValueFilter.QuirkyLength,
            ),
        )

    @staticmethod
    def get_indent(propertyValue: CssPropertyValue) -> float:
        indentValue = length_to_point(propertyValue)
        if mathutil.are_equal(indentValue, -sys.float_info.max):
            indentValue = 0.0
        return indentValue