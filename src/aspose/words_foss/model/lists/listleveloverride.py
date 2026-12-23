from __future__ import annotations

import copy
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.pair import Pair
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.lists.listlevel import ListLevel
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


class ListLevelOverride:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, document: DocumentBase, levelNumber: int, /) -> None: ...
    def __init__(self, document: DocumentBase = ..., levelNumber: int = ..., /) -> None:
        self.StartAtRaw: int = 1
        self.IsStartAt: bool = False
        self.IsFormatting: bool = False
        self.WriteStartAt: bool = True
        self.Undocumented1: int = 0
        self.Undocumented2: int = 0
        self.__list_level: ListLevel = None
        if document is not ...:
            self.__list_level = ListLevel(document, levelNumber)

    def clone(self, destination: DocumentBase) -> ListLevelOverride:
        lhs = copy.copy(self)
        lhs.__list_level = self.__list_level.clone(destination)
        return lhs

    def equals(self, other: ListLevelOverride, alreadyComparedLinkedStyles: HashSetGeneric[Pair]) -> bool:
        if not self.list_level.equals_core(other.list_level, alreadyComparedLinkedStyles):
            return False

        # DS: Skip cases with formatting for a while.
        if self.IsFormatting or other.IsFormatting:
            return True

        # WORDSNET-18958 Comparison of overrides should take in attention starting value override.
        # Starting value overrides are equal when both overridden with same values or both not overridden.
        return (self.IsStartAt == other.IsStartAt) and (
            not self.IsStartAt or (self.StartAtRaw == other.StartAtRaw)
        )

    def __eq__(self, other: object) -> bool:
        return isinstance(other, ListLevelOverride) and self.equals(other, set())

    def get_hash_code(self) -> int:
        hash_code = self.list_level.get_hash_code()
        if self.IsFormatting:
            return hash_code

        hash_code = (hash_code * 397) ^ int(self.IsStartAt)
        if self.IsStartAt:
            hash_code = (hash_code * 397) ^ self.StartAtRaw

        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def list_level(self) -> ListLevel:
        return self.__list_level

    @list_level.setter
    def list_level(self, value: ListLevel) -> None:
        if self.__list_level is not None:
            raise InvalidOperationException("ListLevel object already assigned.")

        self.__list_level = value

    @property
    def start_at_real(self) -> int:
        return self.list_level.start_at if (self.IsStartAt and self.IsFormatting) else self.StartAtRaw