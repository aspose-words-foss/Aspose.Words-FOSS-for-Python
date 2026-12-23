from __future__ import annotations

from typing import overload

from aspose.foundation.base.fixedpoint import FixedPoint


class FixedPoint16Dot16(FixedPoint):
    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self, value: float, /) -> None: ...
    def __init__(self, value: int | float, /) -> None:
        if isinstance(value, float):
            value = self.from_double_core(value)
        # FixedPoint.clamp is the one-value clamp; this class's clamp(min, max) hides it by name.
        clamped = FixedPoint.clamp(self, value)
        self.__value = ((clamped + 2**31) & 0xFFFFFFFF) - 2**31

    def abs(self) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.abs_core(self.__value))

    def add(self, other: FixedPoint16Dot16) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.add_core(self.__value, other.value))

    def clamp(self, min: FixedPoint16Dot16, max: FixedPoint16Dot16) -> FixedPoint16Dot16:
        if self.__value < min.value:
            return min
        if self.__value > max.value:
            return max
        return self

    def div(self, other: FixedPoint16Dot16) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.div_core(self.__value, other.value))

    @property
    def double_value(self) -> float:
        return self.to_double_core(self.__value)

    @overload
    def equals(self, other: FixedPoint16Dot16, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: FixedPoint16Dot16 | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return self.__value == other.value

    @property
    def fraction_length(self) -> int:
        return 16

    def get_hash_code(self) -> int:
        return self.__value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def less(self, other: FixedPoint16Dot16) -> bool:
        return self.less_core(self.__value, other.value)

    @property
    def max_value(self) -> int:
        return 2147483647

    @property
    def min_value(self) -> int:
        return -2147483648

    def mul(self, other: FixedPoint16Dot16) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.mul_core(self.__value, other.value))

    def neg(self) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.neg_core(self.__value))

    def sqrt(self) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.sqrt_core(self.__value))

    def sub(self, other: FixedPoint16Dot16) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.sub_core(self.__value, other.value))

    def to_2_dot_14(self) -> "FixedPoint2Dot14":
        from aspose.foundation.base.fixedpoint2dot14 import FixedPoint2Dot14

        return FixedPoint2Dot14(self.__value >> 2)

    @property
    def value(self) -> int:
        return self.__value
