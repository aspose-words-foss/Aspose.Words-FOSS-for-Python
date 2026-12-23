from __future__ import annotations
from abc import abstractmethod

from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from aspose.words_foss.model.fields.expressions.operators.operator import Operator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
else:
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


class UnaryOperator(Operator, IExecutionItem):
    def evaluate(self, calculationStack: ConstantStack) -> Constant:
        operand = calculationStack.pop()
        if operand.is_error:
            return operand

        double_constant = Operator.parse_double_operand(operand)
        if double_constant is None:
            return ErrorConstant.create_syntax_error()

        return self.evaluate_core(double_constant)

    @abstractmethod
    def evaluate_core(self, operand: DoubleConstant) -> Constant:
        raise NotImplementedError

    @property
    def is_unary(self) -> bool:
        return True