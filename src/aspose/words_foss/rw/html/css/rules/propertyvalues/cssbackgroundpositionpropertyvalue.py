from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue


class CssBackgroundPositionPropertyValue(CssPropertyValue):
    def __init__(self, x: CssValue, y: CssValue) -> None:
        super().__init__(CssValueList(x, y))
        self.__x: CssValue = x
        self.__y: CssValue = y

    @property
    def x(self) -> CssValue:
        return self.__x

    @property
    def y(self) -> CssValue:
        return self.__y