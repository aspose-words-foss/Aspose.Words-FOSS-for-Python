from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.booleanconstant import BooleanConstant
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    BooleanConstant = _lazy_import(globals(), 'BooleanConstant', 'aspose.words_foss.model.fields.expressions.constants.booleanconstant', 'BooleanConstant')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


class Operator:
    @property
    def is_left_parenthesis(self) -> bool:
        return False

    @property
    def is_right_parenthesis(self) -> bool:
        return False

    @property
    def is_unary(self) -> bool:
        return False

    @property
    def is_unary_minus(self) -> bool:
        return False

    @property
    def order(self) -> int:
        raise NotImplementedError

    @staticmethod
    def parse_double_operand(operand: Constant) -> DoubleConstant:
        if isinstance(operand, DoubleConstant):
            return operand

        if isinstance(operand, BooleanConstant):
            return DoubleConstant(operand.value_double)

        return None