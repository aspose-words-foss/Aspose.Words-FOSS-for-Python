from __future__ import annotations
import base64

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


class EncryptionInfoReader:
    def __init__(self) -> None:
        self.__salt_size: int = 0
        self.__block_size: int = 0
        self.__key_bits: int = 0
        self.__hash_size: int = 0
        self.__spin_count: int = 0
        self.__cipher_algorithm: str = None
        self.__cipher_chaining: str = None
        self.__hash_algorithm: str = None
        self.__salt_value: list[int] = None

    @property
    def block_size(self) -> int:
        return self.__block_size

    @property
    def cipher_algorithm(self) -> str:
        return self.__cipher_algorithm

    @property
    def cipher_chaining(self) -> str:
        return self.__cipher_chaining

    @property
    def hash_algorithm(self) -> str:
        return self.__hash_algorithm

    @property
    def hash_size(self) -> int:
        return self.__hash_size

    @property
    def key_bits(self) -> int:
        return self.__key_bits

    def process_tag(self, xmlReader: NrxXmlReader) -> bool:
        name = xmlReader.local_name
        if name == "saltSize":
            self.__salt_size = xmlReader.value_as_int
        elif name == "blockSize":
            self.__block_size = xmlReader.value_as_int
        elif name == "keyBits":
            self.__key_bits = xmlReader.value_as_int
        elif name == "hashSize":
            self.__hash_size = xmlReader.value_as_int
        elif name == "cipherAlgorithm":
            self.__cipher_algorithm = xmlReader.value
        elif name == "cipherChaining":
            self.__cipher_chaining = xmlReader.value
        elif name == "hashAlgorithm":
            self.__hash_algorithm = xmlReader.value
        elif name == "saltValue":
            text = "".join(xmlReader.value.split())
            self.__salt_value = list(base64.b64decode(text, validate=True))
        elif name == "spinCount":
            self.__spin_count = xmlReader.value_as_int
        else:
            return False

        return True

    @property
    def salt_size(self) -> int:
        return self.__salt_size

    @property
    def salt_value(self) -> list[int]:
        return self.__salt_value

    @property
    def spin_count(self) -> int:
        return self.__spin_count