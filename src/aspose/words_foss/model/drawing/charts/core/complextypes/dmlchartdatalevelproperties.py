from __future__ import annotations

import copy


class DmlChartDataLevelProperties:
    def __init__(self) -> None:
        self.__value_count = 0
        self.__format_code = None
        self.__name = None

    def clone(self) -> DmlChartDataLevelProperties:
        return copy.copy(self)

    @property
    def format_code(self) -> str:
        return self.__format_code

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.__format_code = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def value_count(self) -> int:
        return self.__value_count

    @value_count.setter
    def value_count(self, value: int) -> None:
        self.__value_count = value