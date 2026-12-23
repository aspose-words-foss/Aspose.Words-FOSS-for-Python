from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class DmlHierarchicalPropertyBag(IDmlHierarchicalPropertyBag):
    def __init__(self) -> None:
        self.__parent_bag_provider: IDmlHierarchicalPropertyBagParentProvider = None
        self.__extension_properties: IDmlHierarchicalPropertyBag = None
        self.__properties: IntToObjDictionary[object] = IntToObjDictionary()

    def clone(self) -> IDmlHierarchicalPropertyBag:
        clone = copy.copy(self)
        clone.__properties = IntToObjDictionary(self.__properties)
        if self.__parent_bag_provider is not None:
            clone.__parent_bag_provider = self.__parent_bag_provider.clone()
        return clone

    @staticmethod
    def contains_attribute(attributes: list[int], attribute: int) -> bool:
        if attributes is None:
            return False

        for attr in attributes:
            if attr == attribute:
                return True

        return False

    @property
    def count(self) -> int:
        return self.__properties.count

    @property
    def extension_properties(self) -> IDmlHierarchicalPropertyBag:
        return self.__extension_properties

    @extension_properties.setter
    def extension_properties(self, value: IDmlHierarchicalPropertyBag) -> None:
        self.__extension_properties = value

    def get_direct_property(self, key: int) -> object:
        return self.__properties[key]

    def get_property(self, key: int) -> object:
        # Properties specified in extension overrides properties specified on the base collection.
        value = None
        if self.__extension_properties is not None:
            value = self.__extension_properties.get_direct_property(key)

        if value is None:
            value = self.__properties[key]
            if value is None and self.parent_bag_provider is not None:
                parent_bag = self.parent_bag_provider.parent_bag
                if parent_bag is not None:
                    return parent_bag.get_property(key)

        return value

    def has_non_default_formatting(self, attributesToIgnore: list[int], parent: IDmlHierarchicalPropertyBag) -> bool:
        if self.count == 0 and (self.__extension_properties is None or self.__extension_properties.count == 0):
            return False

        if parent is None and (self.parent_bag_provider is None or self.parent_bag_provider.parent_bag is None):
            return True

        parent_bag = parent if parent is not None else self.parent_bag_provider.parent_bag

        enumerator = self.__properties.get_enumerator()
        while enumerator.move_next():
            key = enumerator.current_key
            if self.contains_attribute(attributesToIgnore, key):
                continue

            value = self.get_property(key)
            if value is None:
                continue

            parent_value = parent_bag.get_property(key)
            if not (value == parent_value):
                return True

        return False

    def is_property_specified(self, key: int) -> bool:
        return self.__properties.contains_key(key)

    @property
    def parent_bag_provider(self) -> IDmlHierarchicalPropertyBagParentProvider:
        return self.__parent_bag_provider

    @parent_bag_provider.setter
    def parent_bag_provider(self, value: IDmlHierarchicalPropertyBagParentProvider) -> None:
        self.__parent_bag_provider = value

    def remove(self, key: int) -> None:
        self.__properties.remove(key)

    def remove_all(self) -> None:
        self.__properties.clear()

    def set_property(self, key: int, value: object) -> None:
        if value is not None:
            self.__properties[key] = value
        else:
            if self.__properties.contains_key(key):
                self.remove(key)