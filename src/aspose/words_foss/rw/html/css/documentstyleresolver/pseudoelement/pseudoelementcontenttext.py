from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentpart import PseudoElementContentPart
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor


class PseudoElementContentText(PseudoElementContentPart):
    def __init__(self, text: str) -> None:
        self.__text: str = text

    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        visitor.visit_text(self.__text)

    def to_string(self) -> str:
        return '"' + self.__text + '"'

    def __str__(self) -> str:
        return self.to_string()