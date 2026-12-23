from __future__ import annotations
import math

from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


class ModFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        x = parameters[0].value_double
        y = parameters[1].value_double

        if y == 0.0:
            return ErrorConstant("!Zero Divide")

        # If field format does not specified, MS Word uses maximum number of decimal places from arguments of MOD function for result.
        double_first_parameter = parameters[0] if isinstance(parameters[0], DoubleConstant) else None
        double_second_parameter = parameters[1] if isinstance(parameters[1], DoubleConstant) else None
        number_of_decimal_places = max(
            double_first_parameter.number_of_digits_after_decimal_point if double_first_parameter is not None else 0,
            double_second_parameter.number_of_digits_after_decimal_point if double_second_parameter is not None else 0,
        )
        # C# % on doubles takes the sign of the dividend, as math.fmod does.
        try:
            remainder = math.fmod(x, y)
        except ValueError:
            remainder = math.nan
        return DoubleConstant.create_from(parameters[0], parameters[1], remainder, number_of_decimal_places)

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return constantType == ConstantType.Double

    @property
    def parameter_count_max(self) -> int:
        return 2

    @property
    def parameter_count_min(self) -> int:
        return 2