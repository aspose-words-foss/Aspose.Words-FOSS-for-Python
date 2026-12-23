from abc import ABC, abstractmethod


class IMac(ABC):
    @abstractmethod
    def compute_hash(self, content: list[int]) -> list[int]:
        raise NotImplementedError

    @abstractmethod
    def init(self, key: list[int]) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def size(self) -> int:
        raise NotImplementedError