from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import NumberFormatting
else:
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')


class CssLength:
    ZeroDefault: CssLength

    def __init__(self, value: float, isCustom: bool) -> None:
        self.__value = float(value)
        self.__is_custom = isCustom

    def __str__(self) -> str:
        return self.to_string()

    @property
    def is_custom(self) -> bool:
        return self.__is_custom

    def to_string(self) -> str:
        is_custom = "custom" if self.__is_custom else "default"
        return NumberFormatting.double(self.__value, None, None) + "; " + is_custom

    @property
    def value(self) -> float:
        return self.__value

    @staticmethod
    def op_addition(a: CssLength, b: CssLength) -> CssLength:
        return CssLength(a.value + b.value, a.is_custom or b.is_custom)

    @staticmethod
    def op_subtraction(a: CssLength, b: CssLength) -> CssLength:
        return CssLength(a.value - b.value, a.is_custom or b.is_custom)

    @staticmethod
    def op_unary_negation(a: CssLength) -> CssLength:
        return CssLength(-a.value, a.is_custom)


CssLength.ZeroDefault = CssLength(0.0, False)