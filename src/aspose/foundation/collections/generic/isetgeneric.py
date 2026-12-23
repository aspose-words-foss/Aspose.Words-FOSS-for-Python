from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class ISetGeneric(Generic[T], ABC):
    @abstractmethod
    def add(self, item: T) -> bool:
        raise NotImplementedError

    @abstractmethod
    def clear(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def contains(self, item: T) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def count(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def remove(self, item: T) -> bool:
        raise NotImplementedError