from __future__ import annotations
from aspose.words_foss.rw.html.parser.conditionalexpression import ConditionalExpression
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.features import Features


class And(ConditionalExpression):
    def __init__(self, left: ConditionalExpression, right: ConditionalExpression) -> None:

        self.__left_expression: ConditionalExpression = left
        self.__right_expression: ConditionalExpression = right

    def matches(self, features: Features) -> bool:
        return self.__left_expression.matches(features) and self.__right_expression.matches(features)

    def to_string(self) -> str:
        return self.__left_expression.to_string_as_subexpression() + " & " + self.__right_expression.to_string_as_subexpression()

    def __str__(self) -> str:
        return self.to_string()