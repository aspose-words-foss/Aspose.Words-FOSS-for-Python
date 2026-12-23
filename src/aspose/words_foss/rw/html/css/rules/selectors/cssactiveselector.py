from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssActiveSelector(CssPseudoClassSelector):

    def make_preferable_style_name(self) -> str:
        return "active"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # Our HTML model don't support dynamic states.
        return False

    def to_css(self) -> str:
        return ":active"