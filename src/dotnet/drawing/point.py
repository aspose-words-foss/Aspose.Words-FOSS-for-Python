from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing._values import hash_key
    from dotnet.drawing._values import int32
    from dotnet.drawing._values import text_int
else:
    hash_key = _lazy_import(globals(), 'hash_key', 'dotnet.drawing._values', 'hash_key')
    int32 = _lazy_import(globals(), 'int32', 'dotnet.drawing._values', 'int32')
    text_int = _lazy_import(globals(), 'text_int', 'dotnet.drawing._values', 'text_int')


class Point:

    __slots__ = ("_x", "_y")

    empty: Point

    def __init__(self, x: int = 0, y: int = 0) -> None:
        self._x = int32(x)
        self._y = int32(y)

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def is_empty(self) -> bool:
        return self._x == 0 and self._y == 0

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        return self._x == other._x and self._y == other._y

    def __hash__(self) -> int:
        return hash_key(self._x, self._y)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, Point) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return f"{{X={text_int(self._x)},Y={text_int(self._y)}}}"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"Point{self.to_string()}"


Point.empty = Point()
