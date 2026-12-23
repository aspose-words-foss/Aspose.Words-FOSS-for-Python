from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssRootSelector(CssPseudoClassSelector):
    def make_preferable_style_name(self) -> str:
        return "root"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # In HTML documents, the root is always the <html> element.
        return element.element_name == "html"

    def to_css(self) -> str:
        return ":root"