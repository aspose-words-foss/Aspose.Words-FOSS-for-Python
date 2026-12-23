from __future__ import annotations
from typing import TYPE_CHECKING, Iterator

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.framesets.frameset import Frameset


class FramesetCollection:
    def __init__(self) -> None:
        self.__items: list["Frameset"] = []

    def add(self, frame: "Frameset") -> None:
        self.__items.append(frame)

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator["Frameset"]:
        return iter(self.__items)

    def __iter__(self) -> Iterator["Frameset"]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> "Frameset":
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__items[index]
