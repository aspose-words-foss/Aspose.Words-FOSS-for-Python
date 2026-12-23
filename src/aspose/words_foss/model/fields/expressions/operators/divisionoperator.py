from __future__ import annotations
from aspose.words_foss.model.fields.expressions.operators.binaryoperator import BinaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


class DivisionOperator(BinaryOperator):
    def evaluate_core(self, operand1: DoubleConstant, operand2: DoubleConstant) -> Constant:
        if operand2.value_double == 0.0:
            return ErrorConstant("!Zero Divide")

        # If field format does not specified, MS Word uses sum numbers of decimal places from arguments of division operator, but at least 2, for result.
        number_of_decimal_places = operand1.number_of_digits_after_decimal_point + operand2.number_of_digits_after_decimal_point
        number_of_decimal_places = max(number_of_decimal_places, 2)

        return DoubleConstant.create_from(operand1, operand2, operand1.value_double / operand2.value_double, number_of_decimal_places)

    @property
    def order(self) -> int:
        return 3