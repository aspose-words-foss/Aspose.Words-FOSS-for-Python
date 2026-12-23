from __future__ import annotations
import unicodedata

from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from aspose.words_foss.model.fields.expressions.operators.operator import Operator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')


class BinaryOperator(Operator, IExecutionItem):
    @staticmethod
    def convert_string_constant_to_error(stringConstant: 'StringConstant') -> ErrorConstant:
        value = stringConstant.value_string
        # WORDSNET-13697 Guard against empty string.
        if stringutil.has_chars(value):
            first = value[0]
            # char.IsDigit reads one UTF-16 unit; a character above U+FFFF is a surrogate pair, never a digit.
            if ord(first) <= 0xFFFF and unicodedata.category(first) == "Nd":
                return ErrorConstant.create_syntax_error()

        return ErrorConstant.create_bookmark_error(stringConstant.value_string)

    def evaluate(self, calculationStack: ConstantStack) -> Constant:
        from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

        operand2 = calculationStack.pop()

        if operand2.is_error:
            return operand2

        # Binary operators works with "double" operands only. When one operands can not be parsed to double, we should show error.
        if isinstance(operand2, StringConstant):
            return BinaryOperator.convert_string_constant_to_error(operand2)

        operand1 = calculationStack.pop()

        if operand1.is_error:
            return operand1

        if isinstance(operand1, StringConstant):
            return BinaryOperator.convert_string_constant_to_error(operand1)

        double_constant2 = Operator.parse_double_operand(operand2)
        if double_constant2 is None:
            return DoubleConstant(0.0)

        double_constant1 = Operator.parse_double_operand(operand1)
        if double_constant1 is None:
            return DoubleConstant(0.0)

        return self.evaluate_core(double_constant1, double_constant2)

    def evaluate_core(self, operand1: DoubleConstant, operand2: DoubleConstant) -> Constant:
        raise NotImplementedError