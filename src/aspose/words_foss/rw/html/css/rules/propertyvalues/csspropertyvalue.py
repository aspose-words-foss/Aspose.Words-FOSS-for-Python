from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from dotnet.encoding import StringBuilder
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssPropertyValue:
    __css_values: CssValueList
    __is_inherit: bool
    __is_initial: bool

    @overload
    def __init__(self, cssValue: CssValue, /) -> None: ...
    @overload
    def __init__(self, cssValues: CssValueList, /) -> None: ...
    @overload
    def __init__(self, value: CssPropertyValue, /) -> None: ...
    def __init__(self, cssValue: CssValue | CssValueList | CssPropertyValue, /) -> None:
        if isinstance(cssValue, CssPropertyValue):
            self.__css_values = CssValueList(cssValue.count)
            for i in range(cssValue.count):
                self.__css_values.add(cssValue[i])
        elif isinstance(cssValue, CssValueList):
            self.__css_values = CssValueList(cssValue)
        else:
            self.__css_values = CssValueList(cssValue)
        self.set_properties()

    def contains(self, value: CssValue) -> bool:
        return self.__css_values.contains(value)

    @property
    def count(self) -> int:
        return self.__css_values.count

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: CssPropertyValue, /) -> bool: ...
    @overload
    def equals(self, cssValues: CssValueList, /) -> bool: ...
    @overload
    def equals(self, *cssValues: CssValue) -> bool: ...
    @overload
    def equals(self, value: CssValue, /) -> bool: ...
    def equals(self, *cssValues: object | CssPropertyValue | CssValueList | CssValue) -> bool:
        if len(cssValues) != 1:
            return self.__css_values.equals(*cssValues)
        arg = cssValues[0]
        if isinstance(arg, CssValue):
            return (self.count == 1) and self.__css_values[0].equals(arg)
        if isinstance(arg, CssPropertyValue):
            # Standard reference comparisons.
            if arg is self:
                return True
            return self.__css_values.equals(arg.__css_values)
        if isinstance(arg, CssValueList):
            return self.__css_values.equals(arg)
        if isinstance(arg, list):
            return self.__css_values.equals(*arg)
        return False

    @property
    def first_value(self) -> CssValue:
        return self.__css_values[0]

    def get_hash_code(self) -> int:
        return self.__css_values.get_hash_code()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_inherit(self) -> bool:
        return self.__is_inherit

    @property
    def is_initial(self) -> bool:
        return self.__is_initial

    def parse_as_color(self) -> DrColor:
        if self.count == 1:
            return self.first_value.parse_as_color()
        return None

    def set_properties(self) -> None:
        self.__is_inherit = True
        for i in range(self.__css_values.count):
            css_value = self.__css_values[i]
            if self.__is_inherit and not css_value.equals(CssValue.inherit()):
                self.__is_inherit = False
        self.__is_initial = (self.__css_values.count == 1) and self.__css_values[0].equals(CssValue.initial())

    @overload
    def to_css(self) -> str: ...
    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    def to_css(self, sb: StringBuilder = ..., /) -> str | None:
        if sb is ...:
            sb = StringBuilder()
            self.to_css(sb)
            return sb.to_string()
        if self.is_inherit:
            CssValue.inherit().to_css(sb)
        else:
            self.value_to_css(sb)
        return None

    def value_to_css(self, sb: StringBuilder) -> None:
        for i in range(self.__css_values.count):
            if i != 0:
                sb.append(' ')
            self.__css_values[i].to_css(sb)

    def __getitem__(self, index: int) -> CssValue:
        return self.__css_values[index]