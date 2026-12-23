from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssNumberValue(CssValue):
    def __init__(self, value: float) -> None:
        super().__init__(CssValueType.Number, value)
        self.__value: float = value

    @property
    def double_value(self) -> float:
        return self.__value

    def quirky_length_to_point(self) -> float:
        return CssLengthValue(self.__value, CssUnit.Px).get_length(CssUnit.Pt)

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        text = formatterpal.double_to_str_2_decimals(self.__value)
        if sb is ...:
            return text
        sb.append(text)
        return None