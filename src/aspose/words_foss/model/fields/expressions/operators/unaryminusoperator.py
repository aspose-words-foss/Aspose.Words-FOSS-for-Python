from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.expressions.operators.unaryoperator import UnaryOperator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


class UnaryMinusOperator(UnaryOperator):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, applyParenthesesNegativeStyle: bool, /) -> None: ...

    def __init__(self, applyParenthesesNegativeStyle: bool = ..., /) -> None:
        if applyParenthesesNegativeStyle is ...:
            applyParenthesesNegativeStyle = False
        super().__init__()
        self.__apply_parentheses_negative_style: bool = applyParenthesesNegativeStyle

    def evaluate_core(self, operand: DoubleConstant) -> Constant:
        # If field format does not specified, MS Word uses number of decimal places from argument of minus operator for result.
        result = DoubleConstant.create_from(operand, -operand.value_double, operand.number_of_digits_after_decimal_point)

        if self.__apply_parentheses_negative_style:
            result.is_uses_negative_parentheses = True

        return result

    @property
    def is_unary_minus(self) -> bool:
        return True

    @property
    def order(self) -> int:
        return 1