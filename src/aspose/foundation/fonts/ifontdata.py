import typing
from abc import ABC, abstractmethod


class IFontData(ABC):
    @abstractmethod
    def get_cache_key_internal(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_file_path(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_font_bytes(self) -> list[int]:
        raise NotImplementedError

    @abstractmethod
    def get_size(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_embedded(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def open_stream(self) -> typing.IO[bytes]:
        raise NotImplementedError