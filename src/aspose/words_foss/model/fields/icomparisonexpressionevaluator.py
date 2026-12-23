from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.comparisonevaluationresult import ComparisonEvaluationResult
    from aspose.words_foss.model.fields.comparisonexpression import ComparisonExpression

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class IComparisonExpressionEvaluator(ABC):
    @abstractmethod
    def evaluate(self, field: "Field", expression: ComparisonExpression) -> ComparisonEvaluationResult:
        raise NotImplementedError