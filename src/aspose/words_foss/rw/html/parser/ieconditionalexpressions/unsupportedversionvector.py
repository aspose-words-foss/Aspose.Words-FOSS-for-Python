from __future__ import annotations
from aspose.words_foss.rw.html.parser.ieconditionalexpressions.versionvector import VersionVector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation import ComparisonOperation


class UnsupportedVersionVector(VersionVector):
    def __init__(self, text: str) -> None:
        self.__text = text

    def compare_to(self, other: VersionVector, operation: ComparisonOperation) -> bool:
        return False

    def to_string(self) -> str:
        return self.__text

    def __str__(self) -> str:
        return self.to_string()
