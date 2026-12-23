from __future__ import annotations

from typing import overload

from aspose.foundation.base.fixedpoint import FixedPoint
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.fixedpoint16dot16 import FixedPoint16Dot16
else:
    FixedPoint16Dot16 = _lazy_import(globals(), 'FixedPoint16Dot16', 'aspose.foundation.base.fixedpoint16dot16', 'FixedPoint16Dot16')


class FixedPoint2Dot14(FixedPoint):
    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self, value: float, /) -> None: ...
    def __init__(self, value: int | float, /) -> None:
        if isinstance(value, float):
            value = self.from_double_core(value)
        clamped = self.clamp(value)
        self.__value = ((clamped + 2**15) & 0xFFFF) - 2**15

    @property
    def double_value(self) -> float:
        return self.to_double_core(self.__value)

    @overload
    def equals(self, other: FixedPoint2Dot14, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: FixedPoint2Dot14 | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return self.__value == other.value

    @property
    def float_value(self) -> float:
        return self.double_value

    @property
    def fraction_length(self) -> int:
        return 14

    def get_hash_code(self) -> int:
        # Int16.GetHashCode: the low 16 bits repeated in both halves of the int.
        low = self.__value & 0xFFFF
        code = (low << 16) | low
        return code - 0x100000000 if code >= 0x80000000 else code

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def greater(self, other: FixedPoint2Dot14) -> bool:
        return self.__value > other.value

    @overload
    def greater_or_equal(self, other: FixedPoint2Dot14, /) -> bool: ...
    @overload
    def greater_or_equal(self, other: FixedPoint16Dot16, /) -> bool: ...
    def greater_or_equal(self, other: FixedPoint2Dot14 | FixedPoint16Dot16, /) -> bool:
        if isinstance(other, FixedPoint16Dot16):
            return self.to_16_dot_16_value() >= other.value
        return self.__value >= other.value

    def less(self, other: FixedPoint2Dot14) -> bool:
        return self.__value < other.value

    @property
    def max_value(self) -> int:
        return 32767

    @property
    def min_value(self) -> int:
        return -32768

    def to_16_dot_16(self) -> FixedPoint16Dot16:
        return FixedPoint16Dot16(self.to_16_dot_16_value())

    def to_16_dot_16_value(self) -> int:
        return self.__value << 2

    @property
    def value(self) -> int:
        return self.__value
