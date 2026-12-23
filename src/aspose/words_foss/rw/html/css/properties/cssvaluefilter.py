from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.icssvaluefilter import ICssValueFilter
from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue


class CssValueFilter:
    class CssAnyOfOtherFiltersFilter(ICssValueFilter):
        def __init__(self, filters: list[ICssValueFilter]) -> None:
            self.__filters: list[ICssValueFilter] = filters

        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            for filter_ in self.__filters:
                if filter_.accepts(value, isInQuirksMode):
                    return True
            return False

    class CssColorFilter(ICssValueFilter):
        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            color = value.parse_as_color()
            return color is not None

    class CssNonNegativeNumericFilter(ICssValueFilter):
        def __init__(self, valueType: CssValueType) -> None:
            self.__value_type: CssValueType = valueType

        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            return value.value_type == self.__value_type and value.double_value >= 0

    class CssNonNegativeQuirkyLengthFilter(ICssValueFilter):
        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            return value.is_length(isInQuirksMode) and value.double_value >= 0

    class CssQuirkyLengthFilter(ICssValueFilter):
        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            return value.is_length(isInQuirksMode)

    class CssValueTypeFilter(ICssValueFilter):
        def __init__(self, valueType: CssValueType) -> None:
            self.__value_type: CssValueType = valueType

        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            return value.value_type == self.__value_type

    class CssValuesFilter(ICssValueFilter):
        def __init__(self, values: list[CssValue]) -> None:
            self.__values: list[CssValue] = values

        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            return value.equals_any(*self.__values)

    Number: ICssValueFilter = CssValueTypeFilter(CssValueType.Number)
    Length: ICssValueFilter = CssValueTypeFilter(CssValueType.Length)
    QuirkyLength: ICssValueFilter = CssQuirkyLengthFilter()
    Percentage: ICssValueFilter = CssValueTypeFilter(CssValueType.Percentage)
    NonNegativeNumber: ICssValueFilter = CssNonNegativeNumericFilter(CssValueType.Number)
    NonNegativeLength: ICssValueFilter = CssNonNegativeNumericFilter(CssValueType.Length)
    NonNegativeQuirkyLength: ICssValueFilter = CssNonNegativeQuirkyLengthFilter()
    NonNegativePercentage: ICssValueFilter = CssNonNegativeNumericFilter(CssValueType.Percentage)
    Identifier: ICssValueFilter = CssValueTypeFilter(CssValueType.Identifier)
    String: ICssValueFilter = CssValueTypeFilter(CssValueType.String)
    Hash: ICssValueFilter = CssValueTypeFilter(CssValueType.Hash)
    Color: ICssValueFilter = CssColorFilter()
    Uri: ICssValueFilter = CssValueTypeFilter(CssValueType.Uri)
    Function: ICssValueFilter = CssValueTypeFilter(CssValueType.Function)

    @staticmethod
    def any_of(*filters: ICssValueFilter) -> ICssValueFilter:
        return CssValueFilter.CssAnyOfOtherFiltersFilter(list(filters))

    @staticmethod
    def value(value: CssValue) -> ICssValueFilter:
        return CssValueFilter.values(value)

    @staticmethod
    def values(*values: CssValue) -> ICssValueFilter:
        return CssValueFilter.CssValuesFilter(list(values))