from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class SignFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant

        value = parameters[0].value_double
        if value != value:
            raise ValueError("Function does not accept floating point Not-a-Number values.")
        sign = (value > 0) - (value < 0)
        result = DoubleConstant.create_from(parameters[0], float(sign))
        result.is_uses_negative_parentheses = False
        return result

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return constantType == ConstantType.Double

    @property
    def parameter_count_max(self) -> int:
        return 1

    @property
    def parameter_count_min(self) -> int:
        return 1