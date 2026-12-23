from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
else:
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')


class PathRectangle:
    Default: PathRectangle

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, left: int, top: int, right: int, bottom: int, /) -> None: ...
    def __init__(self, left: int = ..., top: int = ..., right: int = ..., bottom: int = ..., /) -> None:
        self.Left = PathValue()
        self.Top = PathValue()
        self.Right = PathValue()
        self.Bottom = PathValue()
        if left is not ...:
            self.Left = PathValue(left)
            self.Top = PathValue(top)
            self.Right = PathValue(right)
            self.Bottom = PathValue(bottom)

    def clone(self) -> PathRectangle:
        lhs = PathRectangle()
        lhs.Left = self.Left.clone()
        lhs.Top = self.Top.clone()
        lhs.Right = self.Right.clone()
        lhs.Bottom = self.Bottom.clone()
        return lhs

    def equals(self, other: PathRectangle) -> bool:
        if other is None or not isinstance(other, PathRectangle):
            return False
        if self is other:
            return True
        return (
            self.Left.equals(other.Left)
            and self.Top.equals(other.Top)
            and self.Right.equals(other.Right)
            and self.Bottom.equals(other.Bottom)
        )



PathRectangle.Default = PathRectangle(3163, 3163, 18437, 18437)