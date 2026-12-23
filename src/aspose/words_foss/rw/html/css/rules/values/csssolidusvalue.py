from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssSolidusValue(CssValue):
    __solidus_char: str = '/'

    def __init__(self) -> None:
        super().__init__(CssValueType.Solidus, self.__solidus_char)

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        if sb is ...:
            return CssValue.to_css(self)
        sb.append(self.__solidus_char)