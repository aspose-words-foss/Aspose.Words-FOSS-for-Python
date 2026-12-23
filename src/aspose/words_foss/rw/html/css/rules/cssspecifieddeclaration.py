from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpositionpropertyvalue import CssBackgroundPositionPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpropertyvalue import CssBackgroundPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontpropertyvalue import CssFontPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue import CssPageSizePropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
else:
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssSpecifiedDeclaration(CssDeclaration):
    @overload
    def __init__(self, name: str, value: CssPropertyValue, isImportant: bool, /) -> None: ...
    @overload
    def __init__(self, name: str, value: CssPropertyValue, /) -> None: ...
    @overload
    def __init__(self, name: str, cssValue: CssValue, isImportant: bool, /) -> None: ...
    @overload
    def __init__(self, name: str, cssValue: CssValue, /) -> None: ...
    def __init__(self, name: str, value: CssPropertyValue | CssValue, isImportant: bool = ..., /) -> None:
        is_important = False if isImportant is ... else isImportant
        if isinstance(value, CssValue):
            value = CssPropertyValue(value)
        super().__init__(value, is_important)
        if not value.is_inherit and not value.is_initial:
            pass
        self.__name: str = name

    @property
    def property_(self) -> str:
        return self.__name