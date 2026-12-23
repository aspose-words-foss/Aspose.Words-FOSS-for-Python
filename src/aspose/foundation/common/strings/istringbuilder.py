from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.istring import IString


class IStringBuilder(ABC):
    @overload
    def append(self, c: IChar, /) -> IStringBuilder: ...

    @overload
    def append(self, s: IString, /) -> IStringBuilder: ...

    @overload
    def append(self, c: str, source: IChar, /) -> IStringBuilder: ...

    @overload
    def append(self, c: str, count: int, source: IChar, /) -> IStringBuilder: ...

    @abstractmethod
    def append(self, c: IChar | IString | str, source: IChar | int = ..., source_3: IChar = ..., /) -> IStringBuilder:
        raise NotImplementedError

    @overload
    def insert(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...

    @overload
    def insert(self, index: int, s: str, count: int, sources: list[IChar], /) -> IStringBuilder: ...

    @abstractmethod
    def insert(self, index: int, c: str, source: IChar | int, sources: list[IChar] = ..., /) -> IStringBuilder:
        raise NotImplementedError

    @property
    @abstractmethod
    def length(self) -> int:
        raise NotImplementedError

    @length.setter
    @abstractmethod
    def length(self, value: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove(self, startIndex: int, length: int) -> IStringBuilder:
        raise NotImplementedError

    @overload
    def replace(self, oldValue: str, newValue: str, /) -> IStringBuilder: ...

    @overload
    def replace(self, index: int, c: str, source: IChar, /) -> IStringBuilder: ...

    @abstractmethod
    def replace(self, oldValue: str | int, newValue: str, source: IChar = ..., /) -> IStringBuilder:
        raise NotImplementedError

    @abstractmethod
    def to_i_string(self) -> IString:
        raise NotImplementedError

    @abstractmethod
    def __getitem__(self, index: int) -> IChar:
        raise NotImplementedError