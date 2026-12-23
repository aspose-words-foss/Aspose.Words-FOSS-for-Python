from abc import ABC, abstractmethod


class IMathRunPr(ABC):
    @property
    @abstractmethod
    def count(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_dml(self) -> bool:
        raise NotImplementedError