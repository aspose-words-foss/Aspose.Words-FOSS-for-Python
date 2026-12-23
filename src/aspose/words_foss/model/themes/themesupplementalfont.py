from __future__ import annotations

import copy


class ThemeSupplementalFont:
    def __init__(self, script: str, typeface: str) -> None:
        self.__script: str = script
        self.__typeface: str = typeface

    def clone(self) -> ThemeSupplementalFont:
        return copy.copy(self)

    @property
    def script(self) -> str:
        return self.__script

    @property
    def typeface(self) -> str:
        return self.__typeface

    @typeface.setter
    def typeface(self, value: str) -> None:
        self.__typeface = value