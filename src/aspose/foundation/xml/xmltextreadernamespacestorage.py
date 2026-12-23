from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class XmlTextReaderNamespaceStorage:
    def __init__(self, parent: XmlTextReaderNamespaceStorage) -> None:
        self.__namespaces: SortedStringListGeneric[str] = SortedStringListGeneric()
        self.__parent: XmlTextReaderNamespaceStorage = parent

    def convert_to(self) -> dict[str, str]:
        namespaces_map: dict[str, str] = {}
        for item in self.__namespaces:
            namespaces_map[item.key] = item.value
        return namespaces_map

    def is_prefix_defined(self, prefix: str) -> bool:
        storage = self
        while storage is not None:
            if storage.__namespaces.contains_key(prefix):
                return True
            storage = storage.__parent
        return False

    @property
    def namespaces(self) -> SortedStringListGeneric[str]:
        return self.__namespaces