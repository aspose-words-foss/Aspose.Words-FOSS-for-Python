from __future__ import annotations

import copy
from typing import TYPE_CHECKING, Iterator, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.lists import listlevel
    from aspose.words_foss.model.lists import listtype
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    listlevel = _lazy_import(globals(), 'listlevel', 'aspose.words_foss.model.lists', 'listlevel')
    listtype = _lazy_import(globals(), 'listtype', 'aspose.words_foss.model.lists', 'listtype')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class ListLevelCollection:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, document: DocumentBase, listType: ListType, /) -> None: ...

    def __init__(self, document: DocumentBase = ..., listType: ListType = ..., /) -> None:
        self.__items: list[ListLevel] = []
        if document is ...:
            return
        level_count = self.get_expected_level_count(listType)
        for level_index in range(level_count):
            self.__items.append(listlevel.ListLevel(document, level_index))

    def add(self, listLevel: ListLevel) -> None:
        self.__items.append(listLevel)

    def clear(self) -> None:
        self.__items.clear()

    def clone(self, dstDocument: DocumentBase) -> ListLevelCollection:
        lhs: ListLevelCollection = copy.copy(self)
        lhs.__items = [item.clone(dstDocument) for item in self.__items]
        return lhs

    def correct_level(self, level: int) -> int:
        return min(level, self.count - 1)

    @property
    def count(self) -> int:
        return len(self.__items)

    def fetch_list_level(self, level: int) -> ListLevel:
        # WORDSNET-23784 Should check the collection is not empty for resilience.
        return None if self.count == 0 else self[self.correct_level(level)]

    def fix_up_level_count(self, listType: ListType, doc: DocumentBase) -> None:
        expected_level_count = self.get_expected_level_count(listType)

        # Remove excess levels if we have any.
        while len(self.__items) > expected_level_count:
            self.__items.pop()

        # Add more levels if required.
        while len(self.__items) < expected_level_count:
            self.add(listlevel.ListLevel(doc, len(self.__items)))

    def get_enumerator(self) -> Iterator[ListLevel]:
        return iter(self.__items)

    @staticmethod
    def get_expected_level_count(listType: ListType) -> int:
        if listType == listtype.ListType.SingleLevel:
            return 1
        if listType in (listtype.ListType.HybridMultiLevel, listtype.ListType.MultiLevel):
            return listlevel.ListLevel.MaxLevels
        raise InvalidOperationException("Unknown list type.")

    def __iter__(self) -> Iterator[ListLevel]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> ListLevel:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index")
        return self.__items[index]

    def __setitem__(self, index: int, value: ListLevel) -> None:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index")
        self.__items[index] = value


from inspect import getattr_static as _static

ListLevelCollection.__init__ = _api.keywords(_static(ListLevelCollection, '__init__'), False, [[], ['document', 'listType']])
