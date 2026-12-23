from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpositionpropertyvalue import CssBackgroundPositionPropertyValue
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')


class CssBackgroundPropertyValue(CssPropertyValue):

    @overload
    def __init__(self, color: CssValue, image: CssValue, repeat: CssValue, attachment: CssValue, position: CssBackgroundPositionPropertyValue, /) -> None: ...

    @overload
    def __init__(self, linearGradientValues: CssValueList, /) -> None: ...

    def __init__(self, color: CssValue | CssValueList, image: CssValue = ..., repeat: CssValue = ..., attachment: CssValue = ..., position: CssBackgroundPositionPropertyValue = ..., /) -> None:
        if image is ...:
            super().__init__(CssFunctionValue("linear-gradient", color))
        else:
            super().__init__(CssBackgroundPropertyValue.create_values(color, image, repeat, attachment, position))

    @staticmethod
    def create_values(color: CssValue, image: CssValue, repeat: CssValue, attachment: CssValue, position: CssBackgroundPositionPropertyValue) -> CssValueList:
        values = CssValueList()
        if color is not None:
            values.add(color)
        if image is not None:
            values.add(image)
        if repeat is not None:
            values.add(repeat)
        if attachment is not None:
            values.add(attachment)
        if position is not None:
            values.add(position.x)
            values.add(position.y)

        return values