from abc import ABC, abstractmethod


class IShapeAttrSource(ABC):
    @abstractmethod
    def fetch_inherited_shape_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def fetch_shape_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def get_direct_shape_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def remove_shape_attr(self, key: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_shape_attr(self, key: int, value: object) -> None:
        raise NotImplementedError