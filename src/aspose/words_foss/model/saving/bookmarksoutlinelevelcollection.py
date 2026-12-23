from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.collections import KeyValuePair
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class BookmarksOutlineLevelCollection:
    def __init__(self) -> None:
        self.__items: SortedStringListGeneric[int] = SortedStringListGeneric(False)

    def add(self, name: str, outlineLevel: int) -> None:
        if (outlineLevel < 0) or (outlineLevel > 9):
            raise ArgumentOutOfRangeException("outlineLevel")
        self.__items.add(name, outlineLevel)

    def clear(self) -> None:
        for key in list(self.__items.keys):
            self.__items.remove(key)

    def contains(self, name: str) -> bool:
        return self.__items.contains_key(name)

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[KeyValuePair[str, int]]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[KeyValuePair[str, int]]:
        return iter(self.get_enumerator())

    def index_of_key(self, name: str) -> int:
        return self.__items.index_of_key(name)

    def remove(self, name: str) -> None:
        self.__items.remove(name)

    def remove_at(self, index: int) -> None:
        if not (0 <= index < self.__items.count):
            raise ArgumentOutOfRangeException("index")
        self.__items.remove(self.__items.keys[index])

    def __getitem__(self, name: str | int) -> int:
        if isinstance(name, str):
            return self.__items[name]
        return self.__items.values[name]

    def __setitem__(self, name: str | int, value: int) -> None:
        if (value < 0) or (value > 9):
            raise ArgumentOutOfRangeException("value")
        if isinstance(name, str):
            self.__items[name] = value
            return
        key = self.__items.keys[name]
        self.__items[key] = value


from inspect import getattr_static as _static

BookmarksOutlineLevelCollection.add = _api.keywords(_static(BookmarksOutlineLevelCollection, 'add'), False, [['name', 'outlineLevel']])
BookmarksOutlineLevelCollection.get_by_name = _api.indexer(None)
