from __future__ import annotations
from aspose.words_foss.rw.html.parser.conditionalexpression import ConditionalExpression
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.features import Features


class Not(ConditionalExpression):
    def __init__(self, expression: ConditionalExpression) -> None:
        self.__expression: ConditionalExpression = expression

    def matches(self, features: Features) -> bool:
        return not self.__expression.matches(features)

    def to_string(self) -> str:
        return "!" + self.__expression.to_string_as_subexpression()

    def __str__(self) -> str:
        return self.to_string()