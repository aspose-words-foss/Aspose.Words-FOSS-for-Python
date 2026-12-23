from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


def _to_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class IntFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        return DoubleConstant.create_from(parameters[0], float(_to_int32(parameters[0].value_double)))

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return constantType == ConstantType.Double

    @property
    def parameter_count_max(self) -> int:
        return 1

    @property
    def parameter_count_min(self) -> int:
        return 1