from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation import ComparisonOperation


class VersionVector(ABC):
    @abstractmethod
    def compare_to(self, other: "VersionVector", operation: ComparisonOperation) -> bool:
        raise NotImplementedError

    @staticmethod
    def parse(text: str) -> "VersionVector":
        from aspose.words_foss.rw.html.parser.ieconditionalexpressions import numericversionvectorparser
        from aspose.words_foss.rw.html.parser.ieconditionalexpressions import unsupportedversionvector

        parsed_numeric_vector = numericversionvectorparser.parse(text)
        return (
            parsed_numeric_vector
            if parsed_numeric_vector is not None
            else unsupportedversionvector.UnsupportedVersionVector(text)
        )
