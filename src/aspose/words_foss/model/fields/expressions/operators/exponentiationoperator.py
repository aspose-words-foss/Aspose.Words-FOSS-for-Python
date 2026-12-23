from __future__ import annotations
import math

from aspose.words_foss.model.fields.expressions.operators.binaryoperator import BinaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


def _pow(x: float, y: float) -> float:
    """System.Math.Pow: IEEE results where math.pow raises instead."""
    try:
        return math.pow(x, y)
    except OverflowError:
        odd = y == math.floor(y) and math.fmod(y, 2.0) != 0.0
        return -math.inf if x < 0 and odd else math.inf
    except ValueError:
        if x == 0.0:
            odd = y == math.floor(y) and math.fmod(y, 2.0) != 0.0
            negative = math.copysign(1.0, x) < 0 and odd
            return -math.inf if negative else math.inf
        return math.nan


class ExponentiationOperator(BinaryOperator):
    def evaluate_core(self, operand1: DoubleConstant, operand2: DoubleConstant) -> Constant:
        # If field format does not specified, MS Word uses sum numbers of decimal places from arguments of exponentiation operator for result.
        number_of_decimal_places = operand1.number_of_digits_after_decimal_point + operand2.number_of_digits_after_decimal_point
        return DoubleConstant.create_from(operand1, operand2, _pow(operand1.value_double, operand2.value_double), number_of_decimal_places)

    @property
    def order(self) -> int:
        return 2