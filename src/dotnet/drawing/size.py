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


class Size:

    __slots__ = ("_width", "_height")

    empty: Size

    def __init__(self, width: int = 0, height: int = 0) -> None:
        self._width = int32(width)
        self._height = int32(height)

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Size):
            return NotImplemented
        return self._width == other._width and self._height == other._height

    def __hash__(self) -> int:
        return hash_key(self._width, self._height)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, Size) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return f"{{Width={text_int(self._width)}, Height={text_int(self._height)}}}"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"Size{self.to_string()}"


Size.empty = Size()
