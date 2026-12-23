from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.collections import IComparer
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class OpcPackagePartCollection:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, comparer: IComparer[str], /) -> None: ...

    def __init__(self, comparer: IComparer[str] = ..., /) -> None:
        # Have to use sorted string list to ensure the same order of items in .NET and Java so the golds are the same.
        self.__items: SortedStringListGeneric[OpcPackagePart] = (
            SortedStringListGeneric(False) if comparer is ... else SortedStringListGeneric(comparer)
        )

    def add(self, part: OpcPackagePart) -> None:
        self.__items.add(part.name, part)

    def contains(self, name: str) -> bool:
        return self.__items.contains_key(name)

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[OpcPackagePart]:
        return iter(self.__items.values)

    def __iter__(self) -> Iterator[OpcPackagePart]:
        return iter(self.get_enumerator())

    def remove(self, name: str) -> None:
        self.__items.remove(name)

    def __getitem__(self, name: str) -> OpcPackagePart:
        return dictionaryextension.get_value_or_null(self.__items, name)