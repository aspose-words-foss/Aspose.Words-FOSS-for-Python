from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.icustomequality import ICustomEquality


class FitText(IComplexAttr, ICustomEquality):
    def __init__(self, value: int, id: int) -> None:
        self.__value: int = value
        self.__id: int = id

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def clone(self) -> FitText:
        return copy.copy(self)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    @overload
    def equals(self, rhs: FitText, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: FitText | object, /) -> bool:
        if type(rhs) is not type(self):
            return False
        return self.__value == rhs.__value and self.__id == rhs.__id

    def get_hash_code(self) -> int:
        return self.__value ^ self.__id

    def has_same_value(self, layout: ICustomEquality) -> bool:
        # Id is not included because instances with different IDs should be collapsed if the width is equal.
        if type(layout) is not type(self):
            return False
        return self.value == layout.value

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    def to_string(self) -> str:
        return "({0}, 0x{1:x})".format(self.__value, self.__id & 0xFFFFFFFF)

    @property
    def value(self) -> int:
        return self.__value

    @value.setter
    def value(self, value: int) -> None:
        self.__value = value