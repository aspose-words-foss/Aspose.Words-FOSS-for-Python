from __future__ import annotations

import copy
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


class DmlTextPoints:
    __values_in_point: float = 100.0

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: int, /) -> None: ...
    def __init__(self, value: int = ..., /) -> None:
        if value is Ellipsis:
            value = 0
        self.__value: int = value

    def clone(self) -> DmlTextPoints:
        return copy.copy(self)

    @overload
    def equals(self, other: DmlTextPoints, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: DmlTextPoints | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if not isinstance(other, DmlTextPoints):
            return False
        return other.__value == self.__value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def from_emus(emus: float) -> DmlTextPoints:
        return DmlTextPoints.from_points(convertutilcore.emu_to_point(emus))

    @staticmethod
    def from_points(points: float) -> DmlTextPoints:
        scaled: float = points * DmlTextPoints.__values_in_point
        if scaled != scaled:
            value = 0
        elif scaled >= 2147483647.0:
            value = 2147483647
        elif scaled <= -2147483648.0:
            value = -2147483648
        else:
            value = int(scaled)
        return DmlTextPoints(value)

    def get_hash_code(self) -> int:
        return self.__value

    @property
    def value(self) -> int:
        return self.__value

    @property
    def value_in_emus(self) -> float:
        return convertutilcore.point_to_emu(self.value_in_points)

    @property
    def value_in_points(self) -> float:
        return self.__value / DmlTextPoints.__values_in_point