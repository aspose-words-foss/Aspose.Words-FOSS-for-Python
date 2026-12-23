from __future__ import annotations

import copy
from typing import overload


class PathValue:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self, value: int, isFormula: bool, /) -> None: ...
    def __init__(self, value: int = ..., isFormula: bool = ..., /) -> None:
        if value is ...:
            value = 0
        if isFormula is ...:
            isFormula = False
        self.__value: int = value
        self.__is_formula: bool = isFormula

    def clone(self) -> PathValue:
        return copy.copy(self)

    def equals(self, other: PathValue) -> bool:
        if not isinstance(other, PathValue):
            return False
        if other is self:
            return True
        return (self.__value == other.__value) and (self.__is_formula == other.__is_formula)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return hash((self.__value, self.__is_formula))

    @property
    def is_formula(self) -> bool:
        return self.__is_formula

    def to_string(self) -> str:
        return ("@" if self.is_formula else "") + str(self.value)

    def __str__(self) -> str:
        return self.to_string()

    @property
    def value(self) -> int:
        return self.__value