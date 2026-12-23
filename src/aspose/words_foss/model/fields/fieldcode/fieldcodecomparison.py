from __future__ import annotations
from aspose.words_foss.model.fields.expressions.icomparisonexpression import IComparisonExpression
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode


class FieldCodeComparison(IComparisonExpression):
    __left_expression_argument_index: int = 0
    __comparison_operator_argument_index: int = 1
    __right_expression_argument_index: int = 2

    def __init__(self, fieldCode: FieldCode) -> None:
        self.__field_code: FieldCode = fieldCode

    @property
    def comparison_operator(self) -> str:
        return self.__field_code.get_argument_as_string(self.__comparison_operator_argument_index, False)

    @property
    def left_expression(self) -> str:
        return self.__field_code.get_argument_as_string(self.__left_expression_argument_index, False)

    @property
    def left_expression_argument(self) -> FieldArgument:
        return self.__field_code.get_argument(self.__left_expression_argument_index)

    @property
    def right_expression(self) -> str:
        return self.__field_code.get_argument_as_string(self.__right_expression_argument_index, False)

    @property
    def right_expression_argument(self) -> FieldArgument:
        return self.__field_code.get_argument(self.__right_expression_argument_index)