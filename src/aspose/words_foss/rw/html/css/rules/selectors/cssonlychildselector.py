from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssOnlyChildSelector(CssPseudoClassSelector):

    def make_preferable_style_name(self) -> str:
        return "only-child"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        parent = element.get_parent_element()
        if parent is None:
            return False

        # If the element's parent has only one child, this child must be this element.
        first_child = parent.get_first_child_element()
        return (first_child is not None) and (first_child.get_next_sibling_element() is None)

    def to_css(self) -> str:
        return ":only-child"