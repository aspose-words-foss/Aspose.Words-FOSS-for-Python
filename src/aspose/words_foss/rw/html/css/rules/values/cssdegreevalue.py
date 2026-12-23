from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssDegreeValue(CssValue):
    def __init__(self, value: float) -> None:
        super().__init__(CssValueType.Degree, value)
        self.__value: float = value

    def do_equals(self, other: CssValue) -> bool:
        if not isinstance(other, CssDegreeValue):
            return False

        tolerance = 0.005  # This accuracy is enough in HTML.
        other_degree: CssDegreeValue = other
        return mathutil.are_equal(self.__value, other_degree.__value, tolerance)

    @property
    def double_value(self) -> float:
        return self.__value

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        if sb is ...:
            return CssValue.to_css(self)
        sb.append_format("{0}deg", formatterpal.double_to_str_2_decimals(self.__value))
        return None