from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class XmlNamespaceCollection:
    def __init__(self) -> None:
        self.__items: list["XmlNamespace"] = []

    def add(self, xmlNamespace: "XmlNamespace") -> None:
        self.__items.append(xmlNamespace)

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> "XmlNamespaceCollection":
        lhs = XmlNamespaceCollection()

        for xmlNamespace in self:
            lhs.add(xmlNamespace.clone())

        return lhs

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator["XmlNamespace"]:
        return iter(self.__items)

    def __iter__(self) -> Iterator["XmlNamespace"]:
        return iter(self.get_enumerator())

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        del self.__items[index]

    def __getitem__(self, index: int) -> "XmlNamespace":
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]