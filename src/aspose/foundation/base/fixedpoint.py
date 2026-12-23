from __future__ import annotations
import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

_LONG_MIN = -(1 << 63)
_LONG_MAX = (1 << 63) - 1


def _long(v: int) -> int:
    # C# long arithmetic is unchecked: the result keeps its low 64 bits
    return ((v + (1 << 63)) & ((1 << 64) - 1)) - (1 << 63)


def _int32(v: int) -> int:
    # C# int arithmetic is unchecked: the result keeps its low 32 bits
    return ((v + (1 << 31)) & ((1 << 32) - 1)) - (1 << 31)


def _math_round(v: float) -> float:
    # Math.Round(double): nearest integer, halves to even; NaN and infinities stay
    if math.isnan(v) or math.isinf(v):
        return v
    return float(round(v))


def _double_to_long(v: float) -> int:
    # (long) of a double: truncates toward zero and saturates; NaN gives 0
    if v != v:
        return 0
    if v >= 9223372036854775808.0:
        return _LONG_MAX
    if v <= -9223372036854775808.0:
        return _LONG_MIN
    return math.trunc(v)


class FixedPoint:
    @staticmethod
    def abs_core(a: int) -> int:
        if a == _LONG_MIN:
            # Math.Abs(long.MinValue) throws in C#
            raise OverflowError("Negating the minimum value of a twos complement number is invalid.")
        return abs(a)

    @staticmethod
    def add_core(a: int, b: int) -> int:
        return _long(a + b)

    def clamp(self, value: int) -> int:
        if value > self.max_value:
            return self.max_value
        if value < self.min_value:
            return self.min_value
        return value

    def div_core(self, a: int, b: int) -> int:
        # (a << FractionLength) / b, where C# division truncates toward zero
        x = _long(a << (self.fraction_length & 63))
        if b == 0:
            raise ZeroDivisionError("Attempted to divide by zero.")
        if b == -1 and x == _LONG_MIN:
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        q = abs(x) // abs(b)
        return q if (x < 0) == (b < 0) else -q

    @property
    def double_value(self) -> float:
        raise NotImplementedError

    @property
    def fraction_divider(self) -> float:
        return float(_int32(1 << (self.fraction_length & 31)))

    @property
    def fraction_length(self) -> int:
        raise NotImplementedError

    @overload
    def from_double_core(self, value: float, /) -> int: ...
    @overload
    def from_double_core(value: float, fractionDivider: float, /) -> int: ...
    def from_double_core(self, value: float, fractionDivider: float = ..., /) -> int:
        if isinstance(self, FixedPoint):
            # FromDoubleCore(value): the instance overload rounds by FractionDivider
            divider = self.fraction_divider if fractionDivider is ... else fractionDivider
            return _double_to_long(_math_round(value * divider))
        # FixedPoint.FromDoubleCore(value, fractionDivider): Python binds the first
        # argument to self and the second to value
        return _double_to_long(_math_round(self * value))

    def from_int_core(self, value: int) -> int:
        return _double_to_long(float(value) * self.fraction_divider)

    @staticmethod
    def less_core(a: int, b: int) -> bool:
        return a < b

    @property
    def max_value(self) -> int:
        raise NotImplementedError

    @property
    def min_value(self) -> int:
        raise NotImplementedError

    def mul_core(self, a: int, b: int) -> int:
        return _long(a * b) >> (self.fraction_length & 63)

    @staticmethod
    def neg_core(a: int) -> int:
        return _long(-a)

    def sqrt_core(self, a: int) -> int:
        # Not exactly correct implementation. Ignore for now.
        d = self.to_double_core(a)
        # Math.Sqrt of a negative number is NaN in C#, not an error
        root = math.sqrt(d) if d >= 0 else math.nan
        return self.from_double_core(root)

    @staticmethod
    def sub_core(a: int, b: int) -> int:
        return _long(a - b)

    def to_double_core(self, value: int) -> float:
        return float(value) / self.fraction_divider

    def to_string(self) -> str:
        return NumberFormatting.double(self.double_value, None, CultureInfo.invariant_culture)

    def __str__(self) -> str:
        return self.to_string()