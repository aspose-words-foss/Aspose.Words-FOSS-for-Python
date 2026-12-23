from abc import ABC, abstractmethod


class ICellAttrSource(ABC):
    @abstractmethod
    def clear_cell_attrs(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def fetch_cell_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def fetch_inherited_cell_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def get_direct_cell_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def set_cell_attr(self, key: int, value: object) -> None:
        raise NotImplementedError