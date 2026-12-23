from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing._values import hash_key
    from dotnet.drawing._values import int32
    from dotnet.drawing._values import text_int
    from dotnet.drawing.point import Point
else:
    hash_key = _lazy_import(globals(), 'hash_key', 'dotnet.drawing._values', 'hash_key')
    int32 = _lazy_import(globals(), 'int32', 'dotnet.drawing._values', 'int32')
    text_int = _lazy_import(globals(), 'text_int', 'dotnet.drawing._values', 'text_int')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing.point', 'Point')


class Rectangle:

    __slots__ = ("_x", "_y", "_width", "_height")

    empty: Rectangle

    def __init__(self, x: int = 0, y: int = 0, width: int = 0, height: int = 0) -> None:
        self._x = int32(x)
        self._y = int32(y)
        self._width = int32(width)
        self._height = int32(height)

    @staticmethod
    def from_ltrb(left: int, top: int, right: int, bottom: int) -> Rectangle:
        return Rectangle(left, top, int32(right - left), int32(bottom - top))

    @staticmethod
    def intersect(a: Rectangle, b: Rectangle) -> Rectangle:
        x1 = max(a._x, b._x)
        x2 = min(a.right, b.right)
        y1 = max(a._y, b._y)
        y2 = min(a.bottom, b.bottom)
        if x2 >= x1 and y2 >= y1:
            return Rectangle(x1, y1, int32(x2 - x1), int32(y2 - y1))
        return Rectangle.empty

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    @property
    def left(self) -> int:
        return self._x

    @property
    def top(self) -> int:
        return self._y

    @property
    def right(self) -> int:
        return int32(self._x + self._width)

    @property
    def bottom(self) -> int:
        return int32(self._y + self._height)

    @property
    def location(self) -> Point:
        return Point(self._x, self._y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Rectangle):
            return NotImplemented
        return (self._x == other._x and self._y == other._y and self._width == other._width
                and self._height == other._height)

    def __hash__(self) -> int:
        return hash_key(self._x, self._y, self._width, self._height)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, Rectangle) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return (f"{{X={text_int(self._x)},Y={text_int(self._y)},Width={text_int(self._width)},"
                f"Height={text_int(self._height)}}}")

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"Rectangle{self.to_string()}"


Rectangle.empty = Rectangle()
