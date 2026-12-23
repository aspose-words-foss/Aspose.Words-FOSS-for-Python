from __future__ import annotations
from typing import Generic, Iterator, TypeVar

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

T = TypeVar("T")


class BaseWebExtensionCollection(Generic[T]):
    def __init__(self) -> None:
        self.__items: list[T] = []

    def add(self, item: T) -> None:
        if item is None:
            raise ArgumentNullException("item")
        self.__items.append(item)

    def clear(self) -> None:
        self.__items.clear()

    @property
    def count(self) -> int:
        return len(self.__items)

    @property
    def first(self) -> T:
        return self.__items[0] if len(self.__items) > 0 else None

    def get_enumerator(self) -> Iterator[T]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def last(self) -> T:
        return self.__items[len(self.__items) - 1] if len(self.__items) > 0 else None

    def remove(self, index: int) -> None:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index")
        del self.__items[index]

    def __getitem__(self, index: int) -> T:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index")
        return self.__items[index]

    def __setitem__(self, index: int, value: T) -> None:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index")
        self.__items[index] = value