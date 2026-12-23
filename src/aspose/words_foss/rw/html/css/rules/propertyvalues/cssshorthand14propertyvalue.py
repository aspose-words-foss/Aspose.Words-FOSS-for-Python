from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from dotnet.encoding import StringBuilder
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')


class CssShorthand14PropertyValue(CssPropertyValue):
    @overload
    def __init__(self, topValue: CssPropertyValue, rightValue: CssPropertyValue, bottomValue: CssPropertyValue, leftValue: CssPropertyValue, /) -> None: ...

    @overload
    def __init__(self, topValue: float, rightValue: float, bottomValue: float, leftValue: float, unitType: CssUnit, /) -> None: ...

    def __init__(self, topValue: CssPropertyValue | float, rightValue: CssPropertyValue | float, bottomValue: CssPropertyValue | float, leftValue: CssPropertyValue | float, unitType: CssUnit = ..., /) -> None:
        if isinstance(topValue, CssPropertyValue):
            super().__init__(CssValueList(
                topValue.first_value,
                rightValue.first_value,
                bottomValue.first_value,
                leftValue.first_value))

            self.__top_value: CssValue = topValue.first_value
            self.__right_value: CssValue = rightValue.first_value
            self.__bottom_value: CssValue = bottomValue.first_value
            self.__left_value: CssValue = leftValue.first_value
        else:
            CssShorthand14PropertyValue.__init__(
                self,
                CssPropertyValue(CssLengthValue(topValue, unitType)),
                CssPropertyValue(CssLengthValue(rightValue, unitType)),
                CssPropertyValue(CssLengthValue(bottomValue, unitType)),
                CssPropertyValue(CssLengthValue(leftValue, unitType)))

    def value_to_css(self, sb: StringBuilder) -> None:
        values: list[CssValue] = []
        if self.__top_value.equals(self.__right_value) and self.__top_value.equals(self.__bottom_value) and self.__top_value.equals(self.__left_value):
            values.append(self.__top_value)
        elif self.__top_value.equals(self.__bottom_value) and self.__right_value.equals(self.__left_value):
            values.append(self.__top_value)
            values.append(self.__right_value)
        elif self.__right_value.equals(self.__left_value):
            values.append(self.__top_value)
            values.append(self.__right_value)
            values.append(self.__bottom_value)
        else:
            values.append(self.__top_value)
            values.append(self.__right_value)
            values.append(self.__bottom_value)
            values.append(self.__left_value)

        first_value = True
        for value in values:
            if not first_value:
                sb.append(' ')
            value.to_css(sb)
            first_value = False