from __future__ import annotations

from typing import overload

from aspose.foundation.common.strings.istringbuilder import IStringBuilder
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.systemcharadapter import SystemCharAdapter
    from aspose.foundation.common.strings.systemstringadapter import SystemStringAdapter
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    SystemCharAdapter = _lazy_import(globals(), 'SystemCharAdapter', 'aspose.foundation.common.strings.systemcharadapter', 'SystemCharAdapter')
    SystemStringAdapter = _lazy_import(globals(), 'SystemStringAdapter', 'aspose.foundation.common.strings.systemstringadapter', 'SystemStringAdapter')


class SystemStringBuilderAdapter(IStringBuilder):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, value: StringBuilder, /) -> None: ...
    def __init__(self, capacity: int | StringBuilder = ..., /) -> None:
        if capacity is ...:
            self.__value = StringBuilder()
        elif isinstance(capacity, StringBuilder):
            self.__value = capacity
        else:
            self.__value = StringBuilder(capacity)

    @overload
    def append(self, c: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, c: SystemCharAdapter, /) -> SystemStringBuilderAdapter: ...
    @overload
    def append(self, c: str, source: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, c: str, /) -> SystemStringBuilderAdapter: ...
    @overload
    def append(self, c: str, count: int, source: IChar, /) -> IStringBuilder: ...
    @overload
    def append(self, c: str, count: int, /) -> SystemStringBuilderAdapter: ...
    @overload
    def append(self, s: IString, /) -> IStringBuilder: ...
    @overload
    def append(self, s: SystemStringAdapter, /) -> SystemStringBuilderAdapter: ...
    def append(self, c: IChar | SystemCharAdapter | str | IString | SystemStringAdapter, source: IChar | int = ..., source_3: IChar = ..., /) -> IStringBuilder | SystemStringBuilderAdapter:
        if isinstance(c, str):
            if isinstance(source, int):
                self.__value.append(c, source)
            else:
                self.__value.append(c)
        else:
            self.__value.append(c.value)
        return self

    def get_char(self, index: int) -> SystemCharAdapter:
        return SystemCharAdapter.create(self.__value[index])

    @overload
    def insert(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...
    @overload
    def insert(self, index: int, c: str, /) -> SystemStringBuilderAdapter: ...
    @overload
    def insert(self, index: int, s: str, count: int, sources: list[IChar], /) -> IStringBuilder: ...
    @overload
    def insert(self, index: int, s: str, count: int, /) -> SystemStringBuilderAdapter: ...
    def insert(self, index: int, c: str, source: IChar | int = ..., sources: list[IChar] = ..., /) -> IStringBuilder | SystemStringBuilderAdapter:
        if isinstance(source, int):
            self.__value.insert(index, c, source)
        else:
            self.__value.insert(index, c)
        return self

    @property
    def length(self) -> int:
        return self.__value.length

    @length.setter
    def length(self, value: int) -> None:
        self.__value.length = value

    def remove(self, startIndex: int, length: int) -> IStringBuilder:
        return self.remove_internal(startIndex, length)

    def remove_internal(self, startIndex: int, length: int) -> SystemStringBuilderAdapter:
        self.__value.remove(startIndex, length)
        return self

    @overload
    def replace(self, oldValue: str, newValue: str, /) -> IStringBuilder: ...
    @overload
    def replace(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...
    @overload
    def replace(self, index: int, c: str, /) -> SystemStringBuilderAdapter: ...
    def replace(self, oldValue: str | int, newValue: str, source: IChar = ..., /) -> IStringBuilder | SystemStringBuilderAdapter:
        if isinstance(oldValue, int):
            self.__value[oldValue] = newValue
            return self
        return self.replace_internal(oldValue, newValue)

    def replace_internal(self, oldValue: str, newValue: str) -> SystemStringBuilderAdapter:
        self.__value.replace(oldValue, newValue)
        return self

    def set_char(self, index: int, value: SystemCharAdapter) -> None:
        self.__value[index] = value.value

    def to_i_string(self) -> IString:
        return SystemStringAdapter.create(self.__value.to_string())

    @property
    def value(self) -> StringBuilder:
        return self.__value

    def __getitem__(self, index: int) -> IChar:
        return self.get_char(index)

    def __setitem__(self, index: int, value: IChar) -> None:
        self.set_char(index, value)