from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.heightrule import HeightRule
else:
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')


class Height(InternableComplexAttr, IComplexAttr):
    def __init__(self, rule: HeightRule, value: int) -> None:
        super().__init__()
        self.__rule: HeightRule = HeightRule.Auto
        self.__value: int = 0
        self.rule = rule
        self.value = value

    def clone(self) -> Height:
        return copy.copy(self)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    @overload
    def equals(self, rhs: Height, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: Height | object, /) -> bool:
        if type(rhs) is not type(self):
            return False
        return self.__value == rhs.__value and self.__rule == rhs.__rule

    def get_hash_code(self) -> int:
        h = ((self.__value * 397) ^ int(self.__rule)) & 0xFFFFFFFF
        return h - 0x100000000 if h >= 0x80000000 else h

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def rule(self) -> HeightRule:
        return self.__rule

    @rule.setter
    def rule(self, value: HeightRule) -> None:
        self.notify_changing()
        self.__rule = value
        if value == HeightRule.Auto:
            self.__value = 0

    def to_string(self) -> str:
        if self.__rule == HeightRule.Auto:
            return "(Auto)"
        if self.__rule == HeightRule.AtLeast:
            return "(AtLeast, " + str(self.__value) + ")"
        if self.__rule == HeightRule.Exactly:
            return "(Exactly, " + str(self.__value) + ")"
        return "(?)"

    @property
    def value(self) -> int:
        return 0 if self.__rule == HeightRule.Auto else self.__value

    @value.setter
    def value(self, value: int) -> None:
        self.notify_changing()
        if value == 0:
            self.__rule = HeightRule.Auto
        else:
            if self.__rule == HeightRule.Auto:
                self.__rule = HeightRule.AtLeast
        self.__value = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()