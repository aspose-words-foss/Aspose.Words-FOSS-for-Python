from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.settings.odsorecipientdata import OdsoRecipientData
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class OdsoRecipientDataCollection:
    def __init__(self) -> None:
        self.__items: list[OdsoRecipientData] = []

    def add(self, value: OdsoRecipientData) -> int:
        argumentutil.check_not_null(value, "value")
        self.__items.append(value)
        return len(self.__items) - 1

    def clear(self) -> None:
        self.__items.clear()

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[OdsoRecipientData]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[OdsoRecipientData]:
        return iter(self.get_enumerator())

    def remove_at(self, index: int) -> None:
        self.__check_index(index)
        del self.__items[index]

    def __getitem__(self, index: int) -> OdsoRecipientData:
        self.__check_index(index)
        return self.__items[index]

    def __setitem__(self, index: int, value: OdsoRecipientData) -> None:
        argumentutil.check_not_null(value, "value")
        self.__check_index(index)
        self.__items[index] = value

    def __check_index(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()