from __future__ import annotations

import copy
import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


class DmlAngle:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, value: float, /) -> None: ...

    def __init__(self, value: float = ..., /) -> None:
        if value is ...:
            value = 0.0
        self.__value = float(value)
        self.__raw_value = self.__value

    def clone(self) -> DmlAngle:
        return copy.copy(self)

    @staticmethod
    def create_with_normalization(value: float) -> DmlAngle:
        angle = DmlAngle(value)
        angle.normalize_angle()
        return angle

    @overload
    def equals(self, other: DmlAngle, /) -> bool: ...

    @overload
    def equals(self, obj: object, /) -> bool: ...

    def equals(self, other: DmlAngle | object, /) -> bool:
        if other is None:
            return False
        if self is other:
            return True
        if type(other) is not DmlAngle:
            return False
        a = other.__value
        b = self.__value
        return a == b or (a != a and b != b)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @staticmethod
    def from_degrees(degrees: float) -> DmlAngle:
        return DmlAngle(convertutilcore.degrees_to_dml_angles(degrees))

    @staticmethod
    def from_radians(radians: float) -> DmlAngle:
        return DmlAngle(convertutilcore.radians_to_dml_angles(radians))

    def get_hash_code(self) -> int:
        value = self.__value
        bits = struct.unpack("<q", struct.pack("<d", value))[0]
        if value == 0.0 or value != value:
            bits &= 0x7FF0000000000000
        low = bits & 0xFFFFFFFF
        high = (bits >> 32) & 0xFFFFFFFF
        if low >= 0x80000000:
            low -= 0x100000000
        if high >= 0x80000000:
            high -= 0x100000000
        return low ^ high

    def __hash__(self) -> int:
        return self.get_hash_code()

    def normalize_angle(self) -> None:
        angle360 = convertutilcore.degrees_to_dml_angles(360.0)
        if abs(self.__value) > angle360:
            if math.isfinite(self.__value):
                self.__value = math.fmod(self.__value, angle360)
            else:
                self.__value = math.nan
        while self.__value < 0:
            self.__value += angle360

    @property
    def raw_value_in_degrees(self) -> float:
        return convertutilcore.dml_angles_to_degrees(self.__raw_value)

    @property
    def value(self) -> float:
        return self.__value

    @property
    def value_in_degrees(self) -> float:
        return convertutilcore.dml_angles_to_degrees(self.value)

    @property
    def value_in_radians(self) -> float:
        return convertutilcore.dml_angles_to_radians(self.value)