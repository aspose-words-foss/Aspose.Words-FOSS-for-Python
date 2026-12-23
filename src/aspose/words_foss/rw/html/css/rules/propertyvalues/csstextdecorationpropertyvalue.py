from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList


class CssTextDecorationPropertyValue(CssPropertyValue):
    None_: CssTextDecorationPropertyValue

    @overload
    def __init__(self, textDecoration: CssValue, /) -> None: ...
    @overload
    def __init__(self, values: CssValueList, /) -> None: ...
    @overload
    def __init__(self, value: CssPropertyValue, /) -> None: ...
    def __init__(self, textDecoration: CssValue | CssValueList | CssPropertyValue, /) -> None:
        super().__init__(textDecoration)

    @property
    def is_blink(self) -> bool:
        return self.contains(CssValue.blink())

    @property
    def is_line_through(self) -> bool:
        return self.contains(CssValue.line_through())

    @property
    def is_none(self) -> bool:
        return (self.count == 1) and (self.first_value.equals(CssValue.none()))

    @property
    def is_overline(self) -> bool:
        return self.contains(CssValue.overline())

    @property
    def is_underline(self) -> bool:
        return self.contains(CssValue.underline())


CssTextDecorationPropertyValue.None_ = CssTextDecorationPropertyValue(CssValue.none())