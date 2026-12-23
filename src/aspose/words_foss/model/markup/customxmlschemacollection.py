from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CustomXmlSchemaCollection:
    def __init__(self) -> None:
        self.__items: list[str] = []

    def add(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__items.append(value)

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> CustomXmlSchemaCollection:
        # We don't have derived classes therefore we simply create a new object, don't memberwise clone.
        lhs = CustomXmlSchemaCollection()

        for item in self:
            lhs.add(item)

        return lhs

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[str]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[str]:
        return iter(self.get_enumerator())

    def index_of(self, value: str) -> int:
        try:
            return self.__items.index(value)
        except ValueError:
            return -1

    def remove(self, name: str) -> None:
        try:
            self.__items.remove(name)
        except ValueError:
            pass

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        del self.__items[index]

    def __getitem__(self, index: int) -> str:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]

    def __setitem__(self, index: int, value: str) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        self.__items[index] = value