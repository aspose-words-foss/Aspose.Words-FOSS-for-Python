from __future__ import annotations
from abc import ABC

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor


class PseudoElementContentPart(ABC):
    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        raise NotImplementedError