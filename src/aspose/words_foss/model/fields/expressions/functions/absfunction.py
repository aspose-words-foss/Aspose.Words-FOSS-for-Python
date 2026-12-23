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


class AbsFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        # If field format does not specified, MS Word uses number of decimal places from argument of ABS function for result.
        first = parameters[0]
        double_parameter = first if isinstance(first, DoubleConstant) else None
        number_of_decimal_places = double_parameter.number_of_digits_after_decimal_point if double_parameter is not None else 0
        return DoubleConstant.create_from(first, abs(first.value_double), number_of_decimal_places)

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return constantType == ConstantType.Double

    @property
    def parameter_count_max(self) -> int:
        return 1

    @property
    def parameter_count_min(self) -> int:
        return 1