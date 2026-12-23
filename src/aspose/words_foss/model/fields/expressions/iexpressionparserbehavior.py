from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.expressions.executionqueue import ExecutionQueue
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext


class IExpressionParserBehavior(ABC):
    @abstractmethod
    def is_delimiter(self, c: str, expression: str, position: int, builder: StringBuilder) -> bool:
        raise NotImplementedError

    @abstractmethod
    def normalize_execution_queue(self, queue: ExecutionQueue, context: FieldContext, expression: str) -> ExecutionQueue:
        raise NotImplementedError

    @abstractmethod
    def normalize_expression(self, expression: list[object], context: FieldContext) -> list[object]:
        raise NotImplementedError