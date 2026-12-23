from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssSelectorMatcher(ABC):
    def __init__(self, selector: CssSelector, documentMode: CssDocumentMode) -> None:

        self.__selector: CssSelector = selector
        self.__document_mode: CssDocumentMode = documentMode

    @property
    def document_mode(self) -> CssDocumentMode:
        return self.__document_mode

    @abstractmethod
    def pop(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def push(self, element: IElementProvider) -> bool:
        raise NotImplementedError

    @property
    def selector(self) -> CssSelector:
        return self.__selector