from abc import ABC, abstractmethod


class IImageDataSource(ABC):
    @property
    @abstractmethod
    def has_image_bytes(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def image_bytes(self) -> list[int]:
        raise NotImplementedError

    @image_bytes.setter
    @abstractmethod
    def image_bytes(self, value: list[int]) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def source_full_name(self) -> str:
        raise NotImplementedError

    @source_full_name.setter
    @abstractmethod
    def source_full_name(self, value: str) -> None:
        raise NotImplementedError