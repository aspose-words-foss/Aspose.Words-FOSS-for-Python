from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.properties.icssvaluefilter import ICssValueFilter
else:
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssIndividualSimplePropertyDef(CssIndividualPropertyDef):
    def __init__(self, name: str, inherited: bool, initialValue: CssValue, valueFilter: ICssValueFilter) -> None:
        super().__init__(
            name,
            inherited,
            CssPropertyValue(initialValue) if initialValue is not None else None,
        )
        self.__value_filter: ICssValueFilter = valueFilter

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        property_value = self.create_property_value(cssValues[startIndex], isInQuirksMode)
        if property_value is not None:
            return CssSpecifiedDeclaration(self.name, property_value, important), 1
        return None, 0

    @overload
    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool, /) -> CssPropertyValue: ...
    @overload
    def create_property_value(self, cssValue: CssValue, isInQuirksMode: bool, /) -> CssPropertyValue: ...
    def create_property_value(self, cssValues: CssValueList | CssValue, isInQuirksMode: bool, /) -> CssPropertyValue:
        if isinstance(cssValues, CssValueList):
            # Only one CSS value is allowed for this property type.
            if cssValues.count != 1:
                return None
            cssValue = cssValues[0]
        else:
            cssValue = cssValues
        if self.__value_filter.accepts(cssValue, isInQuirksMode):
            return CssPropertyValue(cssValue)
        return None