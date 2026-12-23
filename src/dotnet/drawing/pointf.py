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


class PointF:

    __slots__ = ("_x", "_y")

    empty: PointF

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        self._x = single(x)
        self._y = single(y)

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PointF):
            return NotImplemented
        return self._x == other._x and self._y == other._y

    def __hash__(self) -> int:
        return hash_key(self._x, self._y)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, PointF) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return f"{{X={text_single(self._x)}, Y={text_single(self._y)}}}"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"PointF{self.to_string()}"


PointF.empty = PointF()
