from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class TxtListIndentation:
    def __init__(self) -> None:
        self.__count: int = 0
        self.__character: str = "\0"

    @property
    def character(self) -> str:
        return self.__character

    @character.setter
    def character(self, value: str) -> None:
        self.__character = value

    @property
    def count(self) -> int:
        return self.__count

    @count.setter
    def count(self, value: int) -> None:
        argumentutil.check_non_negative(value, "Count")
        self.__count = value

    def get_indent(self, levelNumber: int) -> str:
        if not self.has_indentation or levelNumber <= 0:
            return ""
        return self.__character * (self.__count * levelNumber)

    @property
    def has_indentation(self) -> bool:
        return self.__count > 0 and self.__character != "\0"