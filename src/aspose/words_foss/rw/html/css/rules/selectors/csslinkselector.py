from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssLinkSelector(CssPseudoClassSelector):

    def make_preferable_style_name(self) -> str:
        return "link"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # In HTML4, the link pseudo-classes applies to A elements with an "href" attribute.
        return (element.element_name == "a") and (element.get_attribute_value("href") is not None)

    def to_css(self) -> str:
        return ":link"