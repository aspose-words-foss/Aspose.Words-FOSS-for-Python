from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString


class Int32Constant(Constant):
    def __init__(self, value: int) -> None:
        self.__value: int = value

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.Int32

    def try_convert_to_double(self) -> tuple[bool, float]:
        return True, float(self.__value)

    def try_format_number(self, format: 'RichString', field: 'Field') -> 'FieldFormattingResult':
        return DoubleConstant.try_format_number(float(self.__value), format, field)

    @property
    def value_boolean(self) -> bool:
        return self.__value != 0

    @property
    def value_double(self) -> float:
        return float(self.__value)

    @property
    def value_string(self) -> str:
        return str(self.__value)