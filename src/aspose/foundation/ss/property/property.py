from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class Property:
    def __init__(self, id: int, name: str, value: object) -> None:
        self.__id: int = id
        self.__name: str = name
        self.__value: object = value

    @property
    def has_name(self) -> bool:
        return stringutil.has_chars(self.name)

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def value(self) -> object:
        return self.__value

    @value.setter
    def value(self, value: object) -> None:
        self.__value = value