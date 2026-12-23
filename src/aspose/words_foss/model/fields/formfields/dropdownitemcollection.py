from __future__ import annotations

from typing import Iterator

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class DropDownItemCollection(IComplexAttr):
    MaxItemsCount: int = 25

    def __init__(self) -> None:
        self.__items: list[str] = []

    def add(self, value: str) -> int:
        index = self.count
        self.insert(index, value)
        return index

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> DropDownItemCollection:
        # We don't have derived classes therefore we simply create a new object, don't memberwise clone.
        lhs = DropDownItemCollection()
        for item in self:
            lhs.add(item)
        return lhs

    def contains(self, value: str) -> bool:
        return value in self.__items

    @property
    def count(self) -> int:
        return len(self.__items)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    def get_enumerator(self) -> Iterator[str]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[str]:
        return iter(self.get_enumerator())

    def index_of(self, value: str) -> int:
        try:
            return self.__items.index(value)
        except ValueError:
            return -1

    def insert(self, index: int, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        if self.count >= self.MaxItemsCount:
            raise InvalidOperationException(
                f"There can be a maximum of {self.MaxItemsCount} items in a dropdown form field."
            )
        if not 0 <= index <= len(self.__items):
            raise ArgumentOutOfRangeException("index")
        self.__items.insert(index, value)

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    def remove(self, name: str) -> None:
        if name in self.__items:
            self.__items.remove(name)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException("index")
        del self.__items[index]

    def __getitem__(self, index: int) -> str:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException("index")
        return self.__items[index]

    def __setitem__(self, index: int, value: str) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException("index")
        self.__items[index] = value