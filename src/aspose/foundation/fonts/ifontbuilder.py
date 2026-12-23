import typing
from abc import ABC, abstractmethod


class IFontBuilder(ABC):
    @abstractmethod
    def add_table(self, tag: str, tableData: list[int]) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def sfnt_version(self) -> int:
        raise NotImplementedError

    @sfnt_version.setter
    @abstractmethod
    def sfnt_version(self, value: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_file_to_byte_array(self) -> list[int]:
        raise NotImplementedError

    @abstractmethod
    def write_file_to_stream(self, stream: typing.IO[bytes]) -> None:
        raise NotImplementedError