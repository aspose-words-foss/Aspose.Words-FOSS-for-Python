from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')


class CssVerticalAlign:
    @overload
    def __init__(self, declarations: CssDeclarationCollection, /) -> None: ...
    @overload
    def __init__(self, verticalAlignValue: CssPropertyValue, /) -> None: ...
    def __init__(self, declarations: CssDeclarationCollection | CssPropertyValue, /) -> None:
        self.__vertical_align_value: CssPropertyValue = None
        if isinstance(declarations, CssDeclarationCollection):
            vertical_align_declaration = declarations["vertical-align"]
            if vertical_align_declaration is not None:
                self.__vertical_align_value = vertical_align_declaration.value
        else:
            self.__vertical_align_value = declarations

    @property
    def vertical_align_value(self) -> CssPropertyValue:
        return self.__vertical_align_value