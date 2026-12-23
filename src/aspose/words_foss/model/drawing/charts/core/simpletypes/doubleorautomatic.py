from __future__ import annotations

import copy


class DoubleOrAutomatic:
    def __init__(self) -> None:
        self.__is_null: bool = False
        self.__is_auto: bool = False
        self.__value: float = 0.0

    @staticmethod
    def as_auto(defaultValue: float) -> DoubleOrAutomatic:
        result = DoubleOrAutomatic()
        result.__value = defaultValue
        result.is_auto = True
        return result

    @staticmethod
    def as_null(defaultValue: float) -> DoubleOrAutomatic:
        result = DoubleOrAutomatic()
        result.__value = defaultValue
        result.is_null = True
        return result

    def clone(self) -> DoubleOrAutomatic:
        return copy.copy(self)

    @staticmethod
    def from_double(value: float) -> DoubleOrAutomatic:
        result = DoubleOrAutomatic()
        result.__value = value
        return result

    @property
    def is_auto(self) -> bool:
        return self.__is_auto

    @is_auto.setter
    def is_auto(self, value: bool) -> None:
        self.__is_auto = value
        if value:
            self.__is_null = False

    @property
    def is_null(self) -> bool:
        return self.__is_null

    @is_null.setter
    def is_null(self, value: bool) -> None:
        self.__is_null = value
        if value:
            self.__is_auto = False

    @property
    def is_null_or_auto(self) -> bool:
        return self.__is_null or self.__is_auto

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value
        self.__is_auto = False
        self.__is_null = False