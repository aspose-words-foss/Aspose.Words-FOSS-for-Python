from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.pair import Pair
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _wrap_int32(value: int) -> int:
    return (value + 0x80000000) % 0x100000000 - 0x80000000


class ListLevelOverrideCollection:

    def __init__(self) -> None:
        self.__items: list["ListLevelOverride"] = []

    def add(self, item: "ListLevelOverride") -> None:
        self.__items.append(item)

    def clear(self) -> None:
        self.__items.clear()

    @property
    def count(self) -> int:
        return len(self.__items)

    def equals(self, listLevelOverrides: "ListLevelOverrideCollection") -> bool:
        if not isinstance(listLevelOverrides, ListLevelOverrideCollection):
            return False
        return self.equals_core(listLevelOverrides, HashSetGeneric())

    def equals_core(
        self,
        listLevelOverrides: "ListLevelOverrideCollection",
        alreadyComparedLinkedStyles: HashSetGeneric[Pair],
    ) -> bool:
        if len(self.__items) != listLevelOverrides.count:
            return False
        for i, item in enumerate(self.__items):
            if not item.equals(listLevelOverrides[i], alreadyComparedLinkedStyles):
                return False
        return True

    def get_enumerator(self) -> Iterator["ListLevelOverride"]:
        return iter(self.__items)

    def get_hash_code(self) -> int:
        hash_code = 0
        for item in self.__items:
            hash_code = _wrap_int32((hash_code * 397) ^ item.get_hash_code())
        return hash_code

    def remove(self, item: "ListLevelOverride") -> None:
        if item in self.__items:
            self.__items.remove(item)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        del self.__items[index]

    def __getitem__(self, index: int) -> "ListLevelOverride":
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __iter__(self):
        return iter(self.get_enumerator())