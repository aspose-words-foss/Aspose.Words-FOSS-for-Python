from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.ss.property.property import Property
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class PropertyCollection:
    def __init__(self) -> None:
        self.__items: list[Property] = []

    def add(self, item: Property) -> None:
        self.__items.append(item)

    @property
    def count(self) -> int:
        return len(self.__items)

    @property
    def count_of_properties_with_names(self) -> int:
        result = 0
        for i in range(len(self.__items)):
            if self[i].has_name:
                result += 1
        return result

    def get_by_id(self, id: int) -> Property:
        for i in range(len(self.__items)):
            if self[i].id == id:
                return self[i]
        return None

    def get_by_name(self, name: str) -> Property:
        for i in range(len(self.__items)):
            if self[i].name == name:
                return self[i]
        return None

    @property
    def has_names(self) -> bool:
        for i in range(len(self.__items)):
            if self[i].has_name:
                return True
        return False

    def __getitem__(self, index: int) -> Property:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException()
        return self.__items[index]

    def __setitem__(self, index: int, value: Property) -> None:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException()
        self.__items[index] = value