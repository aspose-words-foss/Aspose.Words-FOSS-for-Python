from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinableselector import CssCombinableSelector


class CssCombinableSelectorMatcher(CssSelectorMatcher):
    def __init__(self, selector: "CssCombinableSelector", documentMode: CssDocumentMode) -> None:
        # Empty constructor.
        super().__init__(selector, documentMode)

    def pop(self) -> None:
        # Empty method. Nothing to do.
        pass

    def push(self, element: IElementProvider) -> bool:
        # Implicit (anonymous) elements are not in the HTML tree and they cannot be selected by selectors.
        return (not element.is_implicit) and self.selector.selects(element, self.document_mode)