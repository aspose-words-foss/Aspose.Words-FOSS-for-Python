from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssEmptySelector(CssPseudoClassSelector):
    def make_preferable_style_name(self) -> str:
        return "empty"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # Check that the element contains neither other elements nor text nodes.
        return element.get_first_child_element() is None and len(element.get_inner_text()) == 0

    def to_css(self) -> str:
        return ":empty"