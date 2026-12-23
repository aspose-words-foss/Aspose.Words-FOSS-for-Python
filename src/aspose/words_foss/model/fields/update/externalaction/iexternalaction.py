from abc import ABC, abstractmethod


class IExternalAction(ABC):
    @property
    @abstractmethod
    def id(self) -> type:
        raise NotImplementedError

    @abstractmethod
    def perform(self) -> None:
        raise NotImplementedError