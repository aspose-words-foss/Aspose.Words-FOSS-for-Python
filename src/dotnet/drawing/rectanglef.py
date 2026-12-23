from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing._values import hash_key
    from dotnet.drawing._values import single
    from dotnet.drawing._values import text_single
else:
    hash_key = _lazy_import(globals(), 'hash_key', 'dotnet.drawing._values', 'hash_key')
    single = _lazy_import(globals(), 'single', 'dotnet.drawing._values', 'single')
    text_single = _lazy_import(globals(), 'text_single', 'dotnet.drawing._values', 'text_single')


class RectangleF:

    __slots__ = ("_x", "_y", "_width", "_height")

    empty: RectangleF

    def __init__(self, x: float = 0.0, y: float = 0.0, width: float = 0.0, height: float = 0.0) -> None:
        self._x = single(x)
        self._y = single(y)
        self._width = single(width)
        self._height = single(height)

    @staticmethod
    def from_ltrb(left: float, top: float, right: float, bottom: float) -> RectangleF:
        left, top = single(left), single(top)
        return RectangleF(left, top, single(right) - left, single(bottom) - top)

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    @property
    def width(self) -> float:
        return self._width

    @property
    def height(self) -> float:
        return self._height

    @property
    def left(self) -> float:
        return self._x

    @property
    def top(self) -> float:
        return self._y

    @property
    def right(self) -> float:
        return single(self._x + self._width)

    @property
    def bottom(self) -> float:
        return single(self._y + self._height)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RectangleF):
            return NotImplemented
        return (self._x == other._x and self._y == other._y and self._width == other._width
                and self._height == other._height)

    def __hash__(self) -> int:
        return hash_key(self._x, self._y, self._width, self._height)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, RectangleF) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return (f"{{X={text_single(self._x)},Y={text_single(self._y)},Width={text_single(self._width)},"
                f"Height={text_single(self._height)}}}")

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"RectangleF{self.to_string()}"


RectangleF.empty = RectangleF()
