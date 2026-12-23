from abc import ABC, abstractmethod


class IBookmarkNode(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @name.setter
    @abstractmethod
    def name(self, value: str) -> None:
        raise NotImplementedError