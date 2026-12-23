from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.features import Features


class ConditionalExpression(ABC):
    @property
    def is_subexpression(self) -> bool:
        return True

    @abstractmethod
    def matches(self, features: Features) -> bool:
        raise NotImplementedError

    @staticmethod
    def parse(text: str) -> ConditionalExpression:
        from aspose.words_foss.rw.html.parser.ieconditionalexpressions.ieconditionalexpressionsparser import IEConditionalExpressionsParser

        parser = IEConditionalExpressionsParser()
        return parser.parse(text)

    def to_string_as_subexpression(self) -> str:
        if self.is_subexpression:
            return "(" + str(self) + ")"
        return str(self)