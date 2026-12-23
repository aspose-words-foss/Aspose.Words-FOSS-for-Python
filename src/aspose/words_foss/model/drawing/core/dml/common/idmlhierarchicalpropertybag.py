from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider


class IDmlHierarchicalPropertyBag(ABC):
    @abstractmethod
    def clone(self) -> "IDmlHierarchicalPropertyBag":
        raise NotImplementedError

    @property
    @abstractmethod
    def count(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def extension_properties(self) -> "IDmlHierarchicalPropertyBag":
        raise NotImplementedError

    @extension_properties.setter
    @abstractmethod
    def extension_properties(self, value: "IDmlHierarchicalPropertyBag") -> None:
        raise NotImplementedError

    @abstractmethod
    def get_direct_property(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def get_property(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def has_non_default_formatting(self, attributesToIgnore: list[int], parent: "IDmlHierarchicalPropertyBag") -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_property_specified(self, key: int) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def parent_bag_provider(self) -> "IDmlHierarchicalPropertyBagParentProvider":
        raise NotImplementedError

    @parent_bag_provider.setter
    @abstractmethod
    def parent_bag_provider(self, value: "IDmlHierarchicalPropertyBagParentProvider") -> None:
        raise NotImplementedError

    @abstractmethod
    def remove(self, key: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_all(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_property(self, key: int, value: object) -> None:
        raise NotImplementedError
