from abc import ABC, abstractmethod


class IReflection(ABC):

    @property
    @abstractmethod
    def blur(self) -> float:
        raise NotImplementedError

    @blur.setter
    @abstractmethod
    def blur(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def distance(self) -> float:
        raise NotImplementedError

    @distance.setter
    @abstractmethod
    def distance(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def reflection_size(self) -> float:
        raise NotImplementedError

    @reflection_size.setter
    @abstractmethod
    def reflection_size(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def reflection_transparency(self) -> float:
        raise NotImplementedError

    @reflection_transparency.setter
    @abstractmethod
    def reflection_transparency(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_reflection(self) -> None:
        raise NotImplementedError