from __future__ import annotations

from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue import CssPageSizePropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssPageSizePropertyValue = _lazy_import(globals(), 'CssPageSizePropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue', 'CssPageSizePropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssPageSizePropertyDef(CssIndividualPropertyDef):
    def __init__(self) -> None:
        super().__init__("size", False, CssPageSizePropertyValue.create_auto())

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        return None, 0

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        # Value: <length>{1,2} | auto | [ <page-size> || [ portrait | landscape] ]
        count = cssValues.count
        if count == 1:
            value = cssValues[0]

            if value.equals(CssValue.auto()):
                return CssPageSizePropertyValue.create_auto()

            if value.value_type == CssValueType.Identifier:
                return CssPageSizePropertyValue.create_page_size(value)

            # MS Word accepts unitless lengths in this case.
            valueAsLength = value.to_length(True)
            if valueAsLength is not None:
                return CssPageSizePropertyValue.create_length(valueAsLength)
        elif count == 2:
            left = cssValues[0]
            right = cssValues[1]
            if (left.value_type == CssValueType.Identifier) and (right.value_type == CssValueType.Identifier):
                return CssPageSizePropertyValue.create_page_size(left, right)

            # MS Word accepts unitless lengths in this case.
            leftAsLength = left.to_length(True)
            rightAsLength = right.to_length(True)

            if (leftAsLength is not None) and (rightAsLength is not None):
                return CssPageSizePropertyValue.create_length(leftAsLength, rightAsLength)

        return None