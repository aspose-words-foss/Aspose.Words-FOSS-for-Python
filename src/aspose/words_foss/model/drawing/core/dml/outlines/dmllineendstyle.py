from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing import arrowlength
    from aspose.words_foss.model.drawing import arrowtype
    from aspose.words_foss.model.drawing import arrowwidth
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.foundation.base import argumentutil
else:
    arrowlength = _lazy_import(globals(), 'arrowlength', 'aspose.words_foss.model.drawing', 'arrowlength')
    arrowtype = _lazy_import(globals(), 'arrowtype', 'aspose.words_foss.model.drawing', 'arrowtype')
    arrowwidth = _lazy_import(globals(), 'arrowwidth', 'aspose.words_foss.model.drawing', 'arrowwidth')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class DmlLineEndStyle:
    def __init__(self) -> None:
        self.__length: ArrowLength = arrowlength.ArrowLength.Medium
        self.__type: ArrowType = arrowtype.ArrowType.None_
        self.__width: ArrowWidth = arrowwidth.ArrowWidth.Medium

    def clone(self) -> DmlLineEndStyle:
        raise NotImplementedError

    def copy_to(self, target: DmlLineEndStyle) -> None:
        target.length = self.length
        target.width = self.width
        target.type_ = self.type_

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (value.type_ == self.type_) and (value.length == self.length) and (value.width == self.width)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = int(self.type_)
        hash_value ^= int(self.length)
        hash_value ^= int(self.width)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def length(self) -> ArrowLength:
        return self.__length

    @length.setter
    def length(self, value: ArrowLength) -> None:
        self.__length = value

    @property
    def type_(self) -> ArrowType:
        return self.__type

    @type_.setter
    def type_(self, value: ArrowType) -> None:
        self.__type = value

    @property
    def width(self) -> ArrowWidth:
        return self.__width

    @width.setter
    def width(self, value: ArrowWidth) -> None:
        self.__width = value