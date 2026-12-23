import typing
from abc import ABC, abstractmethod


class IDocumentReader(ABC):
    @abstractmethod
    def decrypt(self) -> typing.IO[bytes]:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_encrypted(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def read(self) -> None:
        raise NotImplementedError