from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant


class ReferenceExpressionResult:
    def __init__(self, result: Constant, hasLeadingMinusOperator: bool) -> None:

        self.__result = result
        self.__has_leading_minus_operator = hasLeadingMinusOperator

    @property
    def has_leading_minus_operator(self) -> bool:
        return self.__has_leading_minus_operator

    @property
    def result(self) -> Constant:
        return self.__result