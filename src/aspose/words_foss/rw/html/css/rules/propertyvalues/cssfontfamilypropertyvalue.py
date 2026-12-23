from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from dotnet.encoding import StringBuilder
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssFontFamilyPropertyValue(CssPropertyValue):
    @overload
    def __init__(self, fontFamily: CssValue, /) -> None: ...
    @overload
    def __init__(self, *fontFamilies: CssValue) -> None: ...
    @overload
    def __init__(self, fontFamilies: CssValueList, /) -> None: ...
    def __init__(self, *fontFamilies: CssValue | CssValueList) -> None:
        if len(fontFamilies) == 1:
            super().__init__(fontFamilies[0])
        else:
            super().__init__(CssValueList(*fontFamilies))

    def value_to_css(self, sb: StringBuilder) -> None:
        delimiter = ", "
        for i in range(self.count):
            if i != 0:
                sb.append(delimiter)
            self[i].to_css(sb)