from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssDeclaration:
    def __init__(self, value: CssPropertyValue, important: bool) -> None:

        self.__value: CssPropertyValue = value
        self.__important: bool = important

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: CssDeclaration, /) -> bool: ...
    def equals(self, obj: object | CssDeclaration, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if not isinstance(obj, CssDeclaration) or type(obj) is not type(self):
            return False
        return self.__important == obj.__important and self.__value.equals(obj.__value)

    def get_hash_code(self) -> int:
        h = (int(self.__important) * 397) ^ self.__value.get_hash_code()
        h &= 0xFFFFFFFF
        return h - 0x100000000 if h & 0x80000000 else h

    def has_single_value_of_type(self, valueType: CssValueType) -> bool:
        return self.value.count == 1 and self.value.first_value.value_type == valueType

    @property
    def important(self) -> bool:
        return self.__important

    @property
    def property_(self) -> str:
        raise NotImplementedError

    def to_css(self, sb: StringBuilder) -> None:
        sb.append(self.property_)
        sb.append(':')
        self.__value.to_css(sb)
        if self.__important:
            sb.append(" !important")

    def to_string(self) -> str:
        sb = StringBuilder()
        self.to_css(sb)
        return sb.to_string()

    @property
    def value(self) -> CssPropertyValue:
        return self.__value