from __future__ import annotations
from aspose.words_foss.model.formatting.mathattr import IsShown, IsTransparent, IsZeroAscent, IsZeroDescent, IsZeroWidth
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectPhantom(MathObject):
    @property
    def is_shown(self) -> bool:
        return bool(self.fetch_attr(IsShown))

    @is_shown.setter
    def is_shown(self, value: bool) -> None:
        self.set_attr(IsShown, value, not value)

    @property
    def is_transparent(self) -> bool:
        return bool(self.fetch_attr(IsTransparent))

    @is_transparent.setter
    def is_transparent(self, value: bool) -> None:
        self.set_attr(IsTransparent, value, value)

    @property
    def is_zero_ascent(self) -> bool:
        return bool(self.fetch_attr(IsZeroAscent))

    @is_zero_ascent.setter
    def is_zero_ascent(self, value: bool) -> None:
        self.set_attr(IsZeroAscent, value, value)

    @property
    def is_zero_descent(self) -> bool:
        return bool(self.fetch_attr(IsZeroDescent))

    @is_zero_descent.setter
    def is_zero_descent(self, value: bool) -> None:
        self.set_attr(IsZeroDescent, value, value)

    @property
    def is_zero_width(self) -> bool:
        return bool(self.fetch_attr(IsZeroWidth))

    @is_zero_width.setter
    def is_zero_width(self, value: bool) -> None:
        self.set_attr(IsZeroWidth, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Phantom