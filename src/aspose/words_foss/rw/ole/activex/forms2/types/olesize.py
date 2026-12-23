from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


class OleSize:
    def __init__(self, width: int, height: int) -> None:
        self.__width = width
        self.__height = height

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: OleSize, /) -> bool: ...
    def equals(self, obj: object | OleSize, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False
        other = obj
        return self.width == other.width and self.height == other.height

    @staticmethod
    def from_points(widthInPoints: float, heightInPoints: float) -> OleSize:
        return OleSize(
            convertutilcore.point_to_himetric_int(widthInPoints),
            convertutilcore.point_to_himetric_int(heightInPoints),
        )

    @staticmethod
    def from_raw(raw: list[int]) -> OleSize:
        return OleSize(
            int.from_bytes(bytes(raw[0:4]), "little", signed=True),
            int.from_bytes(bytes(raw[4:8]), "little", signed=True),
        )

    def get_hash_code(self) -> int:
        value = (self.width * 397) ^ self.height
        return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    @property
    def height(self) -> int:
        return self.__height

    def to_raw(self) -> list[int]:
        raw = (self.width | (self.height << 32)) & 0xFFFFFFFFFFFFFFFF
        return list(raw.to_bytes(8, "little"))

    def to_string(self) -> str:
        raw = (self.width | (self.height << 32)) & 0xFFFFFFFFFFFFFFFF
        return f"Raw:0x{raw:08X}, (W:{self.width}hm, H:{self.height}hm)"

    @property
    def width(self) -> int:
        return self.__width

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()