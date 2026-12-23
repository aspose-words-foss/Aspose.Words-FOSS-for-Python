from __future__ import annotations
from typing import Iterator

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.tables.cellpr import CellPr
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CellPrCollection(IComplexAttr):
    def __init__(self) -> None:
        super().__init__()
        self.__items: list[AttrCollection] = []

    def add(self, item: AttrCollection) -> None:
        self.__items.append(item)

    @property
    def count(self) -> int:
        return len(self.__items)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        lhs = CellPrCollection()
        for index in range(len(self.__items)):
            lhs.add(attrcollectionextension.clone(self[index]))
        return lhs

    def get_enumerator(self) -> Iterator[AttrCollection]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_hash_code(self) -> int:
        hash_code = 0
        for collection in self.__items:
            if collection is not None:
                hash_code = (((hash_code * 397) & 0xFFFFFFFF) ^ (collection.get_hash_code() & 0xFFFFFFFF)) & 0xFFFFFFFF
        if hash_code & 0x80000000:
            hash_code -= 0x100000000
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def insert(self, index: int, item: AttrCollection) -> None:
        if not 0 <= index <= len(self.__items):
            raise ArgumentOutOfRangeException()
        self.__items.insert(index, item)

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    def __getitem__(self, index: int) -> CellPr:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]

    def __setitem__(self, index: int, value: CellPr) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        self.__items[index] = value