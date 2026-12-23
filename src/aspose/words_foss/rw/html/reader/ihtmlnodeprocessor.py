from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class IHtmlNodeProcessor(ABC):
    @abstractmethod
    def process_cell(self, cellNode: HtmlElementNode) -> None:
        raise NotImplementedError