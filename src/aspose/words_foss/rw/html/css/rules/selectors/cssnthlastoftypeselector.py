from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.cssindexargument import CssIndexArgument
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssNthLastOfTypeSelector(CssPseudoClassSelector):
    def __init__(self, argument: CssIndexArgument) -> None:
        super().__init__()
        self.__argument: CssIndexArgument = argument

    def make_preferable_style_name(self) -> str:
        return "nth-last-of-type(" + self.__argument.get_text() + ")"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        parent = element.get_parent_element()
        if parent is None:
            return False

        # The children are examined in reverse order, but are indexed in direct order.
        # The last child will have the index value of zero, its sibling will have the index value of one, and so on.
        index = 0
        child_elements = parent.get_child_elements()
        for child in reversed(child_elements):
            if child is element:
                return self.__argument.matches(index)

            if child.element_name == element.element_name and child.element_namespace == element.element_namespace:
                index += 1

        # We should not get here. If the element has a parent, the parent's list of children must contain the element.
        return False

    def to_css(self) -> str:
        return ":nth-last-of-type(" + self.__argument.get_text() + ")"