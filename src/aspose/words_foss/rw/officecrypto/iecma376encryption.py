import typing
from abc import ABC, abstractmethod


class IEcma376Encryption(ABC):
    @abstractmethod
    def decrypt(self, encryptionInfo: typing.IO[bytes], encryptedStream: typing.IO[bytes], stream: typing.IO[bytes], password: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def encrypt(self, encryptionInfo: typing.IO[bytes], stream: typing.IO[bytes], encryptedStream: typing.IO[bytes], password: str) -> None:
        raise NotImplementedError