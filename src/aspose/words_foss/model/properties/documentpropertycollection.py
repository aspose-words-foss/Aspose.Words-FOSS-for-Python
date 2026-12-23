from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    DocumentProperty = _lazy_import(globals(), 'DocumentProperty', 'aspose.words_foss.model.properties.documentproperty', 'DocumentProperty')


class DocumentPropertyCollection:
    def __init__(self) -> None:
        self.__items: SortedStringListGeneric[DocumentProperty] = SortedStringListGeneric(False)

    def add(self, name: str, value: object) -> DocumentProperty:
        argumentutil.check_has_chars(name, "name")
        argumentutil.check_not_null(value, "value")

        document_property = DocumentProperty(name, value)
        self.__items.add(name, document_property)

        return document_property

    def add_safe(self, name: str, value: object) -> DocumentProperty:
        argumentutil.check_has_chars(name, "name")
        argumentutil.check_not_null(value, "value")

        document_property = dictionaryextension.get_value_or_null(self.__items, name)
        return document_property if document_property is not None else self.add(name, value)

    def clear(self) -> None:
        # the package's SortedList has no clear(): every key is removed
        for key in list(self.__items.keys):
            self.__items.remove(key)

    def clone(self) -> DocumentPropertyCollection:
        lhs = self.create()

        for item in self.__items:
            document_property = item.value
            lhs.__items.add(item.key, document_property.clone())

        return lhs

    def contains(self, name: str) -> bool:
        return self.__items.contains_key(name)

    @property
    def count(self) -> int:
        return self.__items.count

    def create(self) -> DocumentPropertyCollection:
        raise NotImplementedError

    def get_enumerator(self) -> Iterator[DocumentProperty]:
        # RK This was originally implemented as iterator over items, not over dictionary entries
        # and has to stay that way to avoid breaking customers' code.
        return iter(self.__items.values)

    def __iter__(self):
        return iter(self.get_enumerator())

    def index_of(self, name: str) -> int:
        return self.__items.index_of_key(name)

    def remove(self, name: str) -> None:
        argumentutil.check_has_chars(name, "name")
        self.__items.remove(name)

    def remove_at(self, index: int) -> None:
        self.__items.remove(self.__items.keys[index])

    def __getitem__(self, name: str | int) -> DocumentProperty:
        if isinstance(name, int):
            return self.__items.get_by_index(name)
        argumentutil.check_has_chars(name, "name")
        return dictionaryextension.get_value_or_null(self.__items, name)


DocumentPropertyCollection.get_by_name = _api.indexer(None)
