from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode


class CssOnlyOfTypeSelector(CssPseudoClassSelector):

    def make_preferable_style_name(self) -> str:
        return "only-of-type"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        parent = element.get_parent_element()
        if parent is None:
            return False

        sibling = element.get_previous_sibling_element()
        while sibling is not None:
            if sibling.element_name == element.element_name and sibling.element_namespace == element.element_namespace:
                return False
            sibling = sibling.get_previous_sibling_element()

        sibling = element.get_next_sibling_element()
        while sibling is not None:
            if sibling.element_name == element.element_name and sibling.element_namespace == element.element_namespace:
                return False
            sibling = sibling.get_next_sibling_element()

        # The parent contains the current element, and there are no other child elements with the same name and namespace.
        return True

    def to_css(self) -> str:
        return ":only-of-type"