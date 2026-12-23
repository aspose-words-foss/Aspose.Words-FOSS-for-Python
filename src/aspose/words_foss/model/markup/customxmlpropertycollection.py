from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.words_foss.model.markup.customxmlproperty import CustomXmlProperty
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class CustomXmlPropertyCollection:
    def __init__(self) -> None:
        self.__items: SortedStringListGeneric[CustomXmlProperty] = SortedStringListGeneric()

    def add(self, property: CustomXmlProperty) -> None:
        self.__items.add(property.name, property)

    def add_safe(self, property: CustomXmlProperty) -> None:
        self.__items[property.name] = property

    def clear(self) -> None:
        for key in list(self.__items.keys):
            self.__items.remove(key)

    def clone(self) -> CustomXmlPropertyCollection:
        # We don't have derived classes therefore we simply create a new object, don't memberwise clone.
        lhs = CustomXmlPropertyCollection()
        for item in self:
            lhs.add(item.clone())
        return lhs

    def contains(self, name: str) -> bool:
        return self.__items.contains_key(name)

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[CustomXmlProperty]:
        return iter(self.__items.values)

    def __iter__(self) -> Iterator[CustomXmlProperty]:
        return iter(self.get_enumerator())

    def index_of_key(self, name: str) -> int:
        return self.__items.index_of_key(name)

    def remove(self, name: str) -> None:
        self.__items.remove(name)

    def remove_at(self, index: int) -> None:
        self.__items.remove(self.__items.keys[index])

    def __getitem__(self, name: str | int) -> CustomXmlProperty:
        if isinstance(name, str):
            return dictionaryextension.get_value_or_null(self.__items, name)
        return self.__items.get_by_index(name)


CustomXmlPropertyCollection.get_by_name = _api.indexer(None)
