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


class CssPaddingIndividualPropertyDefBase(CssIndividualSimplePropertyDef):

    def __init__(self, name: str) -> None:
        super().__init__(
            name,
            False,
            CssValue.zero(),
            # <length> | <percentage>
            CssValueFilter.any_of(
                CssValueFilter.NonNegativeQuirkyLength,
                CssValueFilter.NonNegativePercentage))
        # Empty constructor.

    @staticmethod
    def convert_value_to_padding(cssValue: CssValue) -> tuple[bool, float]:
        length = length_to_point(cssValue)
        if not mathutil.are_equal(length, -sys.float_info.max):
            return True, length
        return False, 0.0

    @staticmethod
    def get_padding(propertyValue: CssPropertyValue) -> float:
        padding = 0.0
        if propertyValue.count == 1:
            _, padding = CssPaddingIndividualPropertyDefBase.convert_value_to_padding(
                propertyValue.first_value)
        return padding