from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from dotnet.collections import KeyValuePair
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class VariableCollection:
    def __init__(self) -> None:
        self.__items: SortedStringListGeneric[str] = SortedStringListGeneric(False)

    def add(self, name: str, value: str) -> None:
        # RESILIENCY 16524 / WORDSNET-5100: a value that is not set is stored as an empty string.
        self.__items[name] = value if stringutil.has_chars(value) else ""

    def clear(self) -> None:
        for key in list(self.__items.keys):
            self.__items.remove(key)

    def clone(self) -> VariableCollection:
        # No derived classes: create a new object rather than memberwise clone.
        lhs = VariableCollection()
        for entry in self:
            lhs.add(entry.key, entry.value)
        return lhs

    def contains(self, name: str) -> bool:
        return self.__items.contains_key(name)

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[KeyValuePair[str, str]]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    def index_of_key(self, name: str) -> int:
        return self.__items.index_of_key(name)

    def remove(self, name: str) -> None:
        self.__items.remove(name)

    def remove_at(self, index: int) -> None:
        key = self.__items.keys[index]
        self.__items.remove(key)

    def __getitem__(self, name: str | int) -> str:
        if isinstance(name, int):
            return self.__items.values[name]
        argumentutil.check_has_chars(name, "name")
        return self.__items.get_safe(name, "")

    def __setitem__(self, name: str | int, value: str) -> None:
        if isinstance(name, int):
            key = self.__items.keys[name]
            self.__items[key] = value if stringutil.has_chars(value) else ""
            return
        argumentutil.check_has_chars(name, "name")
        self.__items[name] = value if stringutil.has_chars(value) else ""


VariableCollection.get_by_name = _api.indexer(None)
