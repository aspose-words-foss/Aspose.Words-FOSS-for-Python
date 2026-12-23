from __future__ import annotations

from typing import Generic, TypeVar, overload

from dotnet.collections import SortedList
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringordinalcomparer
    from aspose.foundation.base import stringordinalignorecasecomparer
    from dotnet.collections import IComparer
else:
    stringordinalcomparer = _lazy_import(globals(), 'stringordinalcomparer', 'aspose.foundation.base', 'stringordinalcomparer')
    stringordinalignorecasecomparer = _lazy_import(globals(), 'stringordinalignorecasecomparer', 'aspose.foundation.base', 'stringordinalignorecasecomparer')

TValue = TypeVar("TValue")


class SortedStringListGeneric(SortedList, Generic[TValue]):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, comparer: IComparer[str], /) -> None: ...
    @overload
    def __init__(self, isCaseSensitive: bool, /) -> None: ...
    def __init__(self, comparer: IComparer[str] | bool = ..., /) -> None:
        if comparer is ...:
            comparer = True
        if isinstance(comparer, bool):
            if comparer:
                comparer = stringordinalcomparer.StringOrdinalComparer.Default
            else:
                comparer = stringordinalignorecasecomparer.StringOrdinalIgnoreCaseComparer.Default
        super().__init__(comparer)

    def add_range(self, other: SortedStringListGeneric[TValue]) -> None:
        for item in other:
            self.add(item.key, item.value)

    def get_by_index(self, index: int) -> TValue:
        return self.values[index]

    def get_key(self, index: int) -> str:
        return self.keys[index]

    def get_safe(self, key: str, defaultValue: TValue) -> TValue:
        if self.contains_key(key):
            return self[key]
        return defaultValue

    def set_by_index(self, index: int, value: TValue) -> None:
        key = self.keys[index]
        self[key] = value