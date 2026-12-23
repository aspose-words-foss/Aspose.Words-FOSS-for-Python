from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')


class RsidTable:
    def __init__(self) -> None:
        self.__rsid_table: SortedIntegerListGeneric[object] = SortedIntegerListGeneric()

    def add(self, rsid: object) -> None:
        if rsid is None:
            return

        value = int(rsid)

        if value == -2147483648:
            return

        if value == 0:
            return

        if not self.__rsid_table.contains_key(value):
            self.__rsid_table.add(value, 0)

    def clear(self) -> None:
        self.__rsid_table.clear()

    def clone(self) -> RsidTable:
        lhs = RsidTable()

        for i in range(self.__rsid_table.count):
            lhs.__rsid_table.add(self.__rsid_table.get_key(i), 0)

        return lhs

    @property
    def count(self) -> int:
        return self.__rsid_table.count

    def __getitem__(self, index: int) -> int:
        return self.__rsid_table.get_key(index)