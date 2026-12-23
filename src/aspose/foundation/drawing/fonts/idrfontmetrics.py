from abc import ABC, abstractmethod


class IDrFontMetrics(ABC):
    @property
    @abstractmethod
    def ascent_points(self) -> float:
        raise NotImplementedError

    @ascent_points.setter
    @abstractmethod
    def ascent_points(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def ascent_raw_points(self) -> float:
        raise NotImplementedError

    @ascent_raw_points.setter
    @abstractmethod
    def ascent_raw_points(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def descent_points(self) -> float:
        raise NotImplementedError

    @descent_points.setter
    @abstractmethod
    def descent_points(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def descent_raw_points(self) -> float:
        raise NotImplementedError

    @descent_raw_points.setter
    @abstractmethod
    def descent_raw_points(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_char_width_points(self, c: int, sizePoints: float) -> float:
        raise NotImplementedError

    @abstractmethod
    def get_raw_char_width_points(self, c: int, sizePoints: float) -> float:
        raise NotImplementedError

    @abstractmethod
    def get_text_width_points(self, text: str, sizePoints: float) -> float:
        raise NotImplementedError

    @property
    @abstractmethod
    def line_spacing_points(self) -> float:
        raise NotImplementedError

    @line_spacing_points.setter
    @abstractmethod
    def line_spacing_points(self, value: float) -> None:
        raise NotImplementedError