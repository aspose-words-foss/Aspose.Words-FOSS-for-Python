from __future__ import annotations

import copy


class CustomCompatibilitySetting:
    def __init__(self, name: str, uri: str, value: str) -> None:
        self.__name: str = name
        self.__uri: str = uri
        self.__value: str = value

    def clone(self) -> CustomCompatibilitySetting:
        return copy.copy(self)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def uri(self) -> str:
        return self.__uri

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value