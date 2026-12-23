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


class SizeF:

    __slots__ = ("_width", "_height")

    empty: SizeF

    def __init__(self, width: float = 0.0, height: float = 0.0) -> None:
        self._width = single(width)
        self._height = single(height)

    @property
    def width(self) -> float:
        return self._width

    @property
    def height(self) -> float:
        return self._height

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SizeF):
            return NotImplemented
        return self._width == other._width and self._height == other._height

    def __hash__(self) -> int:
        return hash_key(self._width, self._height)

    def equals(self, obj: object) -> bool:
        return isinstance(obj, SizeF) and self == obj

    def get_hash_code(self) -> int:
        return hash(self)

    def to_string(self) -> str:
        return f"{{Width={text_single(self._width)}, Height={text_single(self._height)}}}"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"SizeF{self.to_string()}"


SizeF.empty = SizeF()
