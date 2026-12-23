from abc import ABC, abstractmethod


class IFieldArgument(ABC):
    @abstractmethod
    def invalidate_text(self) -> None:
        raise NotImplementedError