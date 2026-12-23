from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
else:
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssContentPropertyDef(CssIndividualPropertyDef):

    def __init__(self) -> None:
        super().__init__("content", False, CssPropertyValue(CssValueList(CssValue.normal())))

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        return None, 0

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        return CssPropertyValue(cssValues)

    def to_computed_value_core(self, specifiedValue: CssPropertyValue, cssContex: CssCascadeContext) -> CssPropertyValue:
        if cssContex.is_pseudo_element:
            if specifiedValue.count == 1 and specifiedValue[0].equals(CssValue.normal()):
                return CssPropertyValue(CssValueList(CssValue.none()))
            return specifiedValue
        return CssPropertyValue(CssValueList(CssValue.normal()))