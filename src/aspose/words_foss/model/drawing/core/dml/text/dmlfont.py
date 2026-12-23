from __future__ import annotations

import copy
from typing import overload


class DmlFont:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, typeface: str, /) -> None: ...
    def __init__(self, typeface: str = ..., /) -> None:
        self.__panose_setting: str = ""
        self.__similar_character_set: int = 1
        self.__similar_font_family: int = 0
        self.__text_typeface: str = ""
        if typeface is not ...:
            self.__text_typeface = typeface

    def clone(self) -> DmlFont:
        return copy.copy(self)

    @property
    def panose_setting(self) -> str:
        if self.__panose_setting is None:
            self.__panose_setting = ""
        return self.__panose_setting

    @panose_setting.setter
    def panose_setting(self, value: str) -> None:
        self.__panose_setting = value

    @property
    def similar_character_set(self) -> int:
        return self.__similar_character_set

    @similar_character_set.setter
    def similar_character_set(self, value: int) -> None:
        self.__similar_character_set = value

    @property
    def similar_font_family(self) -> int:
        return self.__similar_font_family

    @similar_font_family.setter
    def similar_font_family(self, value: int) -> None:
        self.__similar_font_family = value

    @property
    def text_typeface(self) -> str:
        if self.__text_typeface is None:
            self.__text_typeface = ""
        return self.__text_typeface

    @text_typeface.setter
    def text_typeface(self, value: str) -> None:
        self.__text_typeface = value