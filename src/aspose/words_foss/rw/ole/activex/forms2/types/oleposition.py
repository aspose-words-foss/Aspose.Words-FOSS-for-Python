from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


class OlePosition:
    def __init__(self, top: int, left: int) -> None:
        self.__top = top
        self.__left = left

    def __str__(self) -> str:
        return self.to_string()

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: OlePosition, /) -> bool: ...
    def equals(self, obj: object | OlePosition, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False
        return self.__top == obj.__top and self.__left == obj.__left

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def from_points(topInPoints: float, leftInPoints: float) -> OlePosition:
        return OlePosition(
            convertutilcore.point_to_himetric_int(topInPoints),
            convertutilcore.point_to_himetric_int(leftInPoints),
        )

    @staticmethod
    def from_raw(raw: list[int]) -> OlePosition:
        return OlePosition(
            int.from_bytes(bytes(raw[4:8]), "little", signed=True),
            int.from_bytes(bytes(raw[0:4]), "little", signed=True),
        )

    def get_hash_code(self) -> int:
        return (((self.__top * 397 + 0x80000000) & 0xFFFFFFFF) - 0x80000000) ^ self.__left

    @property
    def left(self) -> int:
        return self.__left

    def to_raw(self) -> list[int]:
        raw = [0] * 8
        raw[4:8] = list((self.__top & 0xFFFFFFFF).to_bytes(4, "little"))
        raw[0:4] = list((self.__left & 0xFFFFFFFF).to_bytes(4, "little"))
        return raw

    def to_string(self) -> str:
        raw = arrayutil.dump_array(self.to_raw())
        top_pt = mathutil.double_to_int(convertutilcore.himetric_to_point(self.__top))
        left_pt = mathutil.double_to_int(convertutilcore.himetric_to_point(self.__left))
        return f"Raw: {raw}, (T:{self.__top}hm ({top_pt}pt), L:{self.__left}hm ({left_pt}pt))"

    @property
    def top(self) -> int:
        return self.__top