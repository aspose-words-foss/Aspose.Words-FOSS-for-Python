from __future__ import annotations

import copy
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class OdsoRecipientData:
    def __init__(self) -> None:
        self.__active: bool = True
        self.__column: int = 0
        self.__unique_tag: list[int] = None
        self.__hash: int = 0

    @property
    def active(self) -> bool:
        return self.__active

    @active.setter
    def active(self, value: bool) -> None:
        self.__active = value

    def clone(self) -> OdsoRecipientData:
        return copy.copy(self)

    @property
    def column(self) -> int:
        return self.__column

    @column.setter
    def column(self, value: int) -> None:
        self.__column = value

    @property
    def hash(self) -> int:
        return self.__hash

    @hash.setter
    def hash(self, value: int) -> None:
        self.__hash = value

    @property
    def unique_tag(self) -> list[int]:
        return self.__unique_tag

    @unique_tag.setter
    def unique_tag(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self.__unique_tag = value

    unique_tag = _api.as_bytes(unique_tag)
