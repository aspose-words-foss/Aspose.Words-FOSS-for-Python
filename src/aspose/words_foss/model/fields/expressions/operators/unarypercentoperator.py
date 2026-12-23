from __future__ import annotations
from aspose.words_foss.model.fields.expressions.operators.unaryoperator import UnaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


class UnaryPercentOperator(UnaryOperator):
    def evaluate_core(self, operand: DoubleConstant) -> Constant:
        # If field format does not specified, MS Word uses number of decimal places from argument of percent operator adding 2 for result.
        return DoubleConstant.create_from(
            operand,
            operand.value_double * 0.01,
            operand.number_of_digits_after_decimal_point + 2,
        )

    @property
    def order(self) -> int:
        return 1