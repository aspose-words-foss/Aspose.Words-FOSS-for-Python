from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.operators.operator import Operator


class OperatorStack:
    def __init__(self) -> None:
        self.__stack: list[Operator] = []

    @property
    def count(self) -> int:
        return len(self.__stack)

    def peek(self) -> Operator:
        return self.__stack[-1]

    def pop(self) -> Operator:
        return self.__stack.pop()

    def push(self, op: Operator) -> None:
        self.__stack.append(op)