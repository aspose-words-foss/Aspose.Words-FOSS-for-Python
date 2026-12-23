from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument


class IComparisonExpression(ABC):
    @property
    @abstractmethod
    def comparison_operator(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def left_expression(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def left_expression_argument(self) -> FieldArgument:
        raise NotImplementedError

    @property
    @abstractmethod
    def right_expression(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def right_expression_argument(self) -> FieldArgument:
        raise NotImplementedError