from abc import ABC, abstractmethod

from dotnet.drawing import Color


class IGlow(ABC):
    @property
    @abstractmethod
    def color(self) -> Color:
        raise NotImplementedError

    @color.setter
    @abstractmethod
    def color(self, value: Color) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def radius(self) -> float:
        raise NotImplementedError

    @radius.setter
    @abstractmethod
    def radius(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_glow(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def transparency(self) -> float:
        raise NotImplementedError

    @transparency.setter
    @abstractmethod
    def transparency(self, value: float) -> None:
        raise NotImplementedError