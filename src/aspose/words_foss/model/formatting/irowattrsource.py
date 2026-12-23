from abc import ABC, abstractmethod


class IRowAttrSource(ABC):
    @abstractmethod
    def clear_row_attrs(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def fetch_inherited_row_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def fetch_row_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def get_direct_row_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def reset_to_default_attrs(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_row_attr(self, key: int, value: object) -> None:
        raise NotImplementedError