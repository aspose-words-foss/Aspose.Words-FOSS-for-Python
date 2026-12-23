from abc import ABC, abstractmethod


class IDmlColorIvertableModifier(ABC):
    @abstractmethod
    def invert(self) -> None:
        raise NotImplementedError