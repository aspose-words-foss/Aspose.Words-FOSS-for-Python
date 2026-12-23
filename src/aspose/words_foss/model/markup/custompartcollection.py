from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.custompart import CustomPart
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CustomPartCollection:
    def __init__(self) -> None:
        self.__items: list[CustomPart] = []

    def __check_index(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.",
            )

    def add(self, part: CustomPart) -> None:
        self.__items.append(part)

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> CustomPartCollection:
        # We don't have derived classes therefore we simply create a new object, don't memberwise clone.
        lhs = CustomPartCollection()
        for item in self.__items:
            lhs.add(item.clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[CustomPart]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[CustomPart]:
        return iter(self.get_enumerator())

    def remove_at(self, index: int) -> None:
        self.__check_index(index)
        del self.__items[index]

    def __getitem__(self, index: int) -> CustomPart:
        self.__check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: CustomPart) -> None:
        self.__check_index(index)
        self.__items[index] = value