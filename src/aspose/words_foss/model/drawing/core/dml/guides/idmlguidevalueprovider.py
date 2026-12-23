from abc import ABC, abstractmethod


class IDmlGuideValueProvider(ABC):
    @abstractmethod
    def get_value(self, guideName: str) -> float:
        raise NotImplementedError