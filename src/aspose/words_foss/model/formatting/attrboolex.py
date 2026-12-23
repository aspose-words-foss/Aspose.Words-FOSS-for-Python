from __future__ import annotations
from typing import overload

from aspose.words_foss.model.formatting.attr import Attr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class AttrBoolEx(Attr):
    __false_value: int = 0
    __true_value: int = 1
    __same_value: int = 128
    __toggle_value: int = 129

    False_: "AttrBoolEx"
    True_: "AttrBoolEx"
    Same: "AttrBoolEx"
    Toggle: "AttrBoolEx"

    def __init__(self, value: int) -> None:
        super().__init__()
        self.__value: int = value

    @classmethod
    def _static_init(cls) -> None:
        cls.False_ = cls(cls.__false_value)
        cls.True_ = cls(cls.__true_value)
        cls.Same = cls(cls.__same_value)
        cls.Toggle = cls(cls.__toggle_value)

    @staticmethod
    def from_bool(value: bool) -> "AttrBoolEx":
        return AttrBoolEx.True_ if value else AttrBoolEx.False_

    def get_hash_code(self) -> int:
        return self.__value

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __str__(self) -> str:
        return self.to_string()

    def invert(self) -> "AttrBoolEx":
        if self.__value == self.__true_value:
            return AttrBoolEx.False_
        if self.__value == self.__false_value:
            return AttrBoolEx.True_
        raise InvalidOperationException("Not expected other boolex values here.")

    @overload
    def resolve_fetch_attr(self, parentAttrs: "AttrCollection", key: int, /) -> "AttrBoolEx": ...
    @overload
    def resolve_fetch_attr(self, dstAttrs: "Font", key: int, /) -> "AttrBoolEx": ...
    def resolve_fetch_attr(self, parentAttrs: "AttrCollection | Font", key: int, /) -> "AttrBoolEx":
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection

        if self.__value == self.__true_value or self.__value == self.__false_value:
            return self
        if self.__value == self.__same_value:
            # New value should be same as the existing value.
            return parentAttrs.fetch_attr(key)
        if self.__value == self.__toggle_value:
            if isinstance(parentAttrs, AttrCollection):
                parent_value = parentAttrs.fetch_attr(key)
                # New value should be the opposite of the existing value.
                return AttrBoolEx.True_ if parent_value.value == self.__toggle_value else parent_value.invert()
            # New value should be the opposite of the existing value of the font.
            return parentAttrs.fetch_attr(key).invert()
        raise InvalidOperationException("Unknown boolex value.")

    def resolve_fetch_inherited_run_attr(self, src: IRunAttrSource, key: int) -> "AttrBoolEx":
        if self.__value == self.__true_value or self.__value == self.__false_value:
            return self
        if self.__value == self.__same_value:
            return src.fetch_inherited_run_attr(key)
        if self.__value == self.__toggle_value:
            return src.fetch_inherited_run_attr(key).invert()
        raise InvalidOperationException("Unknown BoolEx value.")

    def resolve_fetch_inherited_run_attr_with_null(self, src: IRunAttrSource, key: int) -> object:
        if self.__value == self.__true_value:
            return True
        if self.__value == self.__false_value:
            return False
        if self.__value == self.__same_value:
            return None
        if self.__value == self.__toggle_value:
            # Invert the inherited BoolEx value and convert to boolean.
            if src is not None:
                return src.fetch_inherited_run_attr(key).invert().to_bool()
            return None
        raise InvalidOperationException("Unknown BoolEx value.")

    def to_bool(self) -> bool:
        if self.__value == self.__true_value:
            return True
        if self.__value == self.__false_value:
            return False
        raise InvalidOperationException("Not expected other boolex values here.")

    def to_string(self) -> str:
        if self.__value == self.__false_value:
            return "False"
        if self.__value == self.__true_value:
            return "True"
        if self.__value == self.__same_value:
            return "Same"
        if self.__value == self.__toggle_value:
            return "Toggle"
        return ""

    @property
    def value(self) -> int:
        return self.__value


AttrBoolEx._static_init()