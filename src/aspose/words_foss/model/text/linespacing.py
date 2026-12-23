from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')


class LineSpacing(InternableComplexAttr, IComplexAttr):
    def __init__(self, value: int, rule: LineSpacingRule) -> None:
        super().__init__()
        self.__value: int = value
        self.__rule: LineSpacingRule = rule

    def clone(self) -> LineSpacing:
        return copy.copy(self)

    @staticmethod
    def create_default() -> LineSpacing:
        from aspose.words_foss.model.text.parapr import ParaPr

        default_line_spacing = ParaPr.fetch_default_attr(paraattr.LineSpacing)
        return default_line_spacing.clone()

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    @overload
    def equals(self, rhs: LineSpacing, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: LineSpacing | object, /) -> bool:
        if rhs is None or type(rhs) is not type(self):
            return False
        return self.__value == rhs.__value and self.__rule == rhs.__rule

    def get_hash_code(self) -> int:
        h = (self.__value * 397) ^ int(self.__rule)
        return ((h + 2**31) & 0xFFFFFFFF) - 2**31

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def rule(self) -> LineSpacingRule:
        return self.__rule

    @rule.setter
    def rule(self, value: LineSpacingRule) -> None:
        self.notify_changing()
        self.__rule = value

    def to_string(self) -> str:
        return "(" + str(self.__value) + ", " + self.__rule.name + ")"

    @property
    def value(self) -> int:
        return self.__value

    @value.setter
    def value(self, value: int) -> None:
        self.notify_changing()
        self.__value = value

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()