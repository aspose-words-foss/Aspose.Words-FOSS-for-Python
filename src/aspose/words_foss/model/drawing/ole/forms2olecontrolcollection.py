from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class Forms2OleControlCollection:
    def __init__(self) -> None:
        self.__items: "list[Forms2OleControl]" = []

    def add(self, control: "Forms2OleControl") -> "Forms2OleControl":
        self.__items.append(control)
        return control

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> "Iterator[Forms2OleControl]":
        return iter(self.__items)

    def __iter__(self) -> "Iterator[Forms2OleControl]":
        return iter(self.get_enumerator())

    @property
    def items(self) -> "list[Forms2OleControl]":
        return self.__items

    def __getitem__(self, index: int) -> "Forms2OleControl":
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]