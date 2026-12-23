from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssListStylePropertyValue(CssPropertyValue):
    def __init__(self, image: CssValue, type: CssValue, position: CssValue) -> None:
        super().__init__(CssListStylePropertyValue.create_values(image, type, position))

    @staticmethod
    def create_values(image: CssValue, type: CssValue, position: CssValue) -> CssValueList:
        values = CssValueList()
        if image is not None:
            values.add(image)
        if type is not None:
            values.add(type)
        if position is not None:
            values.add(position)
        return values