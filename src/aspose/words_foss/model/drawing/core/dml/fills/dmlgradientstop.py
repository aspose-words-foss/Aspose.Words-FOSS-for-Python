from __future__ import annotations

import math
import struct
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')


def _compare_numbers(a: float, b: float) -> int:
    # Double.CompareTo and Int32.CompareTo: NaN is less than every number and equal to NaN.
    if a < b:
        return -1
    if a > b:
        return 1
    if a == b:
        return 0
    if math.isnan(a):
        return 0 if math.isnan(b) else -1
    return 1


class DmlGradientStop:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, position: float, color: DmlColor, /) -> None: ...
    def __init__(self, position: float = ..., color: DmlColor = ..., /) -> None:
        self.__color: DmlColor = None
        self.__position: float = 0.0
        self.__original_order: int = 0
        if position is not ...:
            self.__position = position
            self.__color = color

    def clone(self) -> DmlGradientStop:
        result = DmlGradientStop()
        result.color = self.color.clone()
        result.position = self.position
        return result

    @property
    def color(self) -> DmlColor:
        if self.__color is None:
            self.__color = DmlHexRgbColor()
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @overload
    def compare_to(self, gradientStop: DmlGradientStop, /) -> int: ...
    @overload
    def compare_to(self, obj: object, /) -> int: ...
    def compare_to(self, gradientStop: DmlGradientStop | object, /) -> int:
        if gradientStop is None:
            raise ArgumentNullException("obj")
        if not isinstance(gradientStop, DmlGradientStop):
            raise ArgumentException("Object is not DmlGradientStop.")
        val = _compare_numbers(self.position, gradientStop.position)
        if val == 0:
            return _compare_numbers(self.original_order, gradientStop.original_order)
        return val

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True
        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False
        value = obj
        left = value.color
        right = self.color
        if left is right:
            same_color = True
        elif left is None or right is None:
            same_color = False
        else:
            same_color = left == right
        return same_color and mathutil.are_equal(value.position, self.position)

    def get_hash_code(self) -> int:
        result = 0
        result ^= self.color.get_hash_code()
        bits = struct.unpack("<q", struct.pack("<d", self.position))[0]
        if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
            bits &= 0x7FF0000000000000
        low = bits & 0xFFFFFFFF
        high = (bits >> 32) & 0xFFFFFFFF
        if low >= 0x80000000:
            low -= 0x100000000
        if high >= 0x80000000:
            high -= 0x100000000
        result ^= low ^ high
        return result

    @property
    def original_order(self) -> int:
        return self.__original_order

    @original_order.setter
    def original_order(self, value: int) -> None:
        self.__original_order = value

    @property
    def position(self) -> float:
        return self.__position

    @position.setter
    def position(self, value: float) -> None:
        self.__position = value

    def to_string(self) -> str:
        culture = CultureInfo.current_culture
        position_text = NumberFormatting.double(self.position, "P1", culture)
        order_text = NumberFormatting.int32(self.original_order, "G", culture)
        return position_text + ": " + str(self.color) + "; <" + order_text + ">"

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()