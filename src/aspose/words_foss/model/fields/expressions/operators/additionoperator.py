from __future__ import annotations
from aspose.words_foss.model.fields.expressions.operators.binaryoperator import BinaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.operators.operator import Operator
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


class AdditionOperator(BinaryOperator):
    def evaluate_core(self, operand1: DoubleConstant, operand2: DoubleConstant) -> Constant:
        # If field format does not specified, MS Word uses maximum number of decimal places from arguments of addition operator for result.
        number_of_decimal_places = max(operand1.number_of_digits_after_decimal_point,
                                       operand2.number_of_digits_after_decimal_point)
        return DoubleConstant.create_from(operand1, operand2, operand1.value_double + operand2.value_double, number_of_decimal_places)

    @property
    def order(self) -> int:
        return 4