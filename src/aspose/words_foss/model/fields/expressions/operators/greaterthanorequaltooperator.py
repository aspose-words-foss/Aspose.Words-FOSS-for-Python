from __future__ import annotations
from aspose.words_foss.model.fields.expressions.operators.binaryoperator import BinaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')


class GreaterThanOrEqualToOperator(BinaryOperator):
    def evaluate_core(self, operand1: DoubleConstant, operand2: DoubleConstant) -> Constant:
        return BooleanConstant(operand1.value_double >= operand2.value_double)

    @property
    def order(self) -> int:
        return 6