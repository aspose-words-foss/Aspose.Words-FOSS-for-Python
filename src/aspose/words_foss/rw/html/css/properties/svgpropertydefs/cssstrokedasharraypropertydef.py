from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssdasharraypropertyvalue import CssDashArrayPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssDashArrayPropertyValue = _lazy_import(globals(), 'CssDashArrayPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssdasharraypropertyvalue', 'CssDashArrayPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssStrokeDasharrayPropertyDef(CssIndividualPropertyDef):
    def __init__(self) -> None:
        super().__init__("stroke-dasharray", True, CssDashArrayPropertyValue.None_)

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        affectedValues = 0
        return (None, affectedValues)

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        # stroke-dasharray CSS property accepts the values: none | < dasharray > | inherit.
        if cssValues.count == 1 and cssValues[0].equals(CssValue.none()):
            propertyValue = CssDashArrayPropertyValue.None_
        elif cssValues.count >= 1:
            legalValues = True
            values = CssValueList()
            for index in range(cssValues.count):
                value = cssValues[index]
                valueType = value.value_type
                if (valueType != CssValueType.Number and
                        valueType != CssValueType.Length and
                        valueType != CssValueType.Percentage and
                        valueType != CssValueType.Comma):
                    legalValues = False
                    break

                if valueType != CssValueType.Comma:
                    values.add(value)

            propertyValue = CssDashArrayPropertyValue(values) if legalValues else None
        else:
            propertyValue = None

        return propertyValue