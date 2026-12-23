from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectMatrixRow(MathObject):
    def __init__(self) -> None:
        super().__init__()
        self.__is_overstrike_row: bool = False

    @property
    def can_be_argument(self) -> bool:
        return False

    @property
    def is_overstrike_row(self) -> bool:
        return self.__is_overstrike_row

    @is_overstrike_row.setter
    def is_overstrike_row(self, value: bool) -> None:
        self.__is_overstrike_row = value

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.MatrixRow