from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')


class CssUnknownPropertyDef(CssPropertyDef):
    def __init__(self, name: str) -> None:
        super().__init__(name, False)

    @overload
    def create_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...

    @overload
    def create_declarations(self, cssValue: CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...

    def create_declarations(self, cssValues: CssValueList | CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection:
        property_value = CssPropertyValue(cssValues)
        return CssDeclarationCollection(CssSpecifiedDeclaration(self.name, property_value, important))