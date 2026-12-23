from __future__ import annotations

import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.drawing import RectangleF
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')


def _to_float32(value: float) -> float:
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _int32(value: int) -> int:
    value &= 0xFFFFFFFF
    return value - 0x100000000 if value & 0x80000000 else value


def _double_hash_code(value: float) -> int:
    bits = struct.unpack("<q", struct.pack("<d", value))[0]
    if value != value or value == 0.0:
        bits &= 0x7FF0000000000000
    return _int32(bits) ^ _int32(bits >> 32)


class DmlPercentageOffsetRectangle:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, leftOffset: float, topOffset: float, rightOffset: float, bottomOffset: float, /) -> None: ...
    @overload
    def __init__(self, other: DmlPercentageOffsetRectangle, /) -> None: ...
    def __init__(self, leftOffset: float | DmlPercentageOffsetRectangle = ..., topOffset: float = ..., rightOffset: float = ..., bottomOffset: float = ..., /) -> None:
        if leftOffset is ...:
            self.__left_offset = 0.0
            self.__top_offset = 0.0
            self.__right_offset = 0.0
            self.__bottom_offset = 0.0
        elif isinstance(leftOffset, DmlPercentageOffsetRectangle):
            self.__left_offset = leftOffset.left_offset
            self.__top_offset = leftOffset.top_offset
            self.__right_offset = leftOffset.right_offset
            self.__bottom_offset = leftOffset.bottom_offset
        else:
            self.__left_offset = float(leftOffset)
            self.__top_offset = float(topOffset)
            self.__right_offset = float(rightOffset)
            self.__bottom_offset = float(bottomOffset)

    def adjust(self, rect: RectangleF) -> RectangleF:
        if self.is_empty:
            return rect

        w = rect.width
        h = rect.height
        left = _to_float32(rect.left + w * self.left_offset)
        right = _to_float32(rect.right - w * self.right_offset)
        top = _to_float32(rect.top + h * self.top_offset)
        bottom = _to_float32(rect.bottom - h * self.bottom_offset)
        return RectangleF.from_ltrb(left, top, right, bottom)

    @property
    def bottom_offset(self) -> float:
        return self.__bottom_offset

    @bottom_offset.setter
    def bottom_offset(self, value: float) -> None:
        self.__bottom_offset = value

    def clone(self) -> DmlPercentageOffsetRectangle:
        result = DmlPercentageOffsetRectangle()
        result.top_offset = self.top_offset
        result.bottom_offset = self.bottom_offset
        result.left_offset = self.left_offset
        result.right_offset = self.right_offset
        return result

    @overload
    def equals(self, other: DmlPercentageOffsetRectangle, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: DmlPercentageOffsetRectangle | object, /) -> bool:
        if other is self:
            return True
        if type(other) is not DmlPercentageOffsetRectangle:
            return False
        return (
            mathutil.are_equal(self.__left_offset, other.left_offset)
            and mathutil.are_equal(self.__top_offset, other.top_offset)
            and mathutil.are_equal(self.__right_offset, other.right_offset)
            and mathutil.are_equal(self.__bottom_offset, other.bottom_offset)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        result = _double_hash_code(self.__bottom_offset)
        result = _int32(result * 397) ^ _double_hash_code(self.__left_offset)
        result = _int32(result * 397) ^ _double_hash_code(self.__right_offset)
        result = _int32(result * 397) ^ _double_hash_code(self.__top_offset)
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return (
            mathutil.is_zero(self.bottom_offset)
            and mathutil.is_zero(self.top_offset)
            and mathutil.is_zero(self.left_offset)
            and mathutil.is_zero(self.right_offset)
        )

    @property
    def left_offset(self) -> float:
        return self.__left_offset

    @left_offset.setter
    def left_offset(self, value: float) -> None:
        self.__left_offset = value

    @property
    def right_offset(self) -> float:
        return self.__right_offset

    @right_offset.setter
    def right_offset(self, value: float) -> None:
        self.__right_offset = value

    @property
    def top_offset(self) -> float:
        return self.__top_offset

    @top_offset.setter
    def top_offset(self, value: float) -> None:
        self.__top_offset = value