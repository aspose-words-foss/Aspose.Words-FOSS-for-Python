from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.icustomequality import ICustomEquality
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.combinebrackets import CombineBrackets
else:
    CombineBrackets = _lazy_import(globals(), 'CombineBrackets', 'aspose.words_foss.model.text.combinebrackets', 'CombineBrackets')


def _int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class FarEastLayout(IComplexAttr, ICustomEquality):
    def __init__(self) -> None:
        self.__combine_brackets: CombineBrackets = CombineBrackets.Default
        self.__combine: bool = False
        self.__vertical: bool = False
        self.__vertical_compress: bool = False
        self.__far_east_layout_id: int = 0

    @property
    def combine(self) -> bool:
        return self.__combine

    @combine.setter
    def combine(self, value: bool) -> None:
        self.__combine = value

    @property
    def combine_brackets(self) -> CombineBrackets:
        return self.__combine_brackets

    @combine_brackets.setter
    def combine_brackets(self, value: CombineBrackets) -> None:
        self.__combine_brackets = value

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, rhs: FarEastLayout, /) -> bool: ...
    def equals(self, obj: object | FarEastLayout, /) -> bool:
        if obj is None or type(obj) is not type(self):
            return False
        rhs = obj
        return (
            self.vertical == rhs.vertical
            and self.combine == rhs.combine
            and self.vertical_compress == rhs.vertical_compress
            and self.combine_brackets == rhs.combine_brackets
            and self.far_east_layout_id == rhs.far_east_layout_id
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def far_east_layout_id(self) -> int:
        return self.__far_east_layout_id

    @far_east_layout_id.setter
    def far_east_layout_id(self, value: int) -> None:
        self.__far_east_layout_id = value

    def get_hash_code(self) -> int:
        hash_code = int(self.vertical)
        hash_code = _int32(_int32(hash_code * 397) ^ int(self.combine))
        hash_code = _int32(_int32(hash_code * 397) ^ int(self.combine_brackets))
        hash_code = _int32(_int32(hash_code * 397) ^ int(self.vertical_compress))
        hash_code = _int32(_int32(hash_code * 397) ^ self.far_east_layout_id)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def has_same_value(self, layout: ICustomEquality) -> bool:
        if layout is None or type(layout) is not type(self):
            return False
        # FarEastLayoutId is not included because layouts with different IDs should be collapsed if the other
        # properties are equal.
        rhs = layout
        return (
            self.vertical == rhs.vertical
            and self.combine == rhs.combine
            and (not self.vertical or self.vertical_compress == rhs.vertical_compress)
            and (not self.combine or self.combine_brackets == rhs.combine_brackets)
        )

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def vertical(self) -> bool:
        return self.__vertical

    @vertical.setter
    def vertical(self, value: bool) -> None:
        self.__vertical = value

    @property
    def vertical_compress(self) -> bool:
        return self.__vertical_compress

    @vertical_compress.setter
    def vertical_compress(self, value: bool) -> None:
        self.__vertical_compress = value