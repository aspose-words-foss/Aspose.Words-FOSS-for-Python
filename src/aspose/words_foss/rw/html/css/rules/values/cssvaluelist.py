from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from dotnet.encoding import StringBuilder
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssValueList:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, other: CssValueList, /) -> None: ...
    @overload
    def __init__(self, *values: CssValue) -> None: ...
    def __init__(self, *values: int | CssValueList | CssValue) -> None:
        self.__values: list[CssValue] = []
        if len(values) == 1 and isinstance(values[0], int):
            if values[0] < 0:
                raise ValueError("Non-negative number required. (Parameter 'capacity')")
            return
        if len(values) == 1 and isinstance(values[0], CssValueList):
            self.__values.extend(values[0].__values)
            return
        self.__values.extend(values)

    def add(self, value: CssValue) -> int:
        self.__values.append(value)
        return len(self.__values) - 1

    def clear(self) -> None:
        self.__values.clear()

    def contains(self, value: CssValue) -> bool:
        i = 0
        while i < self.count:
            if self[i].equals(value):
                return True
            i += 1
        return False

    @property
    def count(self) -> int:
        return len(self.__values)

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: CssValueList, /) -> bool: ...
    @overload
    def equals(self, *values: CssValue) -> bool: ...
    @overload
    def equals(self, value: CssValue, /) -> bool: ...
    def equals(self, *values: object | CssValueList | CssValue) -> bool:
        if len(values) == 1 and isinstance(values[0], CssValue):
            # Equals(CssValue value)
            return self.count == 1 and self.__values[0].equals(values[0])
        if len(values) == 1:
            # Equals(object obj): only a CssValueList can be equal to this list
            obj = values[0]
            if not isinstance(obj, CssValueList):
                return False
            other = obj
        else:
            # Equals(params CssValue[] values)
            other = CssValueList(*values)
        # Equals(CssValueList other)
        if other is self:
            return True
        if self.count != other.count:
            return False
        for i in range(self.count):
            if not self.__values[i].equals(other[i]):
                return False
        return True

    def get_enumerator(self) -> Iterator[CssValue]:
        return iter(self.__values)

    def get_hash_code(self) -> int:
        result = 0
        for value in self.__values:
            result = ((result * 397) ^ value.get_hash_code()) & 0xFFFFFFFF
        if result >= 0x80000000:
            result -= 0x100000000
        return result

    def get_range(self, index: int, count: int) -> CssValueList:
        if count == -1:
            count = self.count - index
        result = CssValueList(count)
        for i in range(count):
            result.add(self[index + i])
        return result

    def remove(self, value: CssValue) -> None:
        if value in self.__values:
            self.__values.remove(value)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__values):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        del self.__values[index]

    def to_css(self) -> str:
        from aspose.words_foss.rw.html.css.rules.values.csscommavalue import CssCommaValue

        sb = StringBuilder()
        for css_value in self.__values:
            if sb.length > 0 and not isinstance(css_value, CssCommaValue):
                sb.append(' ')
            css_value.to_css(sb)
        return sb.to_string()

    def __getitem__(self, index: int) -> CssValue:
        if not 0 <= index < len(self.__values):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        return self.__values[index]

    def __setitem__(self, index: int, value: CssValue) -> None:
        if not 0 <= index < len(self.__values):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        self.__values[index] = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __iter__(self):
        return iter(self.get_enumerator())