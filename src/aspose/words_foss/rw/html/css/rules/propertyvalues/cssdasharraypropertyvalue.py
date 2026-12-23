from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList


class CssDashArrayPropertyValue(CssPropertyValue):
    None_: CssDashArrayPropertyValue

    @overload
    def __init__(self, value: CssValue, /) -> None: ...

    @overload
    def __init__(self, values: CssValueList, /) -> None: ...

    @overload
    def __init__(self, value: CssPropertyValue, /) -> None: ...

    def __init__(self, value: CssValue | CssValueList | CssPropertyValue, /) -> None:
        # Empty constructor.
        super().__init__(value)


CssDashArrayPropertyValue.None_ = CssDashArrayPropertyValue(CssValue.none())