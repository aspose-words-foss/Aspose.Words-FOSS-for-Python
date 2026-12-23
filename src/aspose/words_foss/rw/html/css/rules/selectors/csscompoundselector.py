from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csscombinableselector import CssCombinableSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssCompoundSelector(CssCombinableSelector):
    def __init__(self, head: CssSimpleSelector, tail: CssCombinableSelector) -> None:
        super().__init__()
        from aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector import CssPseudoElementSelector


        # A pseudo-element must be the last component of a compound selector,
        # so the head cannot be a pseudo-element.

        self.__head: CssSimpleSelector = head
        self.__tail: CssCombinableSelector = tail

    @property
    def head(self) -> CssSimpleSelector:
        return self.__head

    def make_preferable_style_name(self) -> str:
        return self.__head.get_preferable_style_name() + "_" + self.__tail.get_preferable_style_name()

    @property
    def selected_part(self) -> HtmlElementPart:
        # A pseudo-element must be the last component of a compound selector, so we look at the tail
        # to tell whether this selector selects a pseudo-element. The head always selects the real element.
        return self.__tail.selected_part

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # The short-circuit "and" skips tail matching when the head does not match the element.
        return self.__head.selects(element, documentMode) and self.__tail.selects(element, documentMode)

    def selects_pseudo_element(self) -> bool:
        # A pseudo-element must be the last component of a compound selector,
        # so the head cannot be a pseudo-element.
        return self.__tail.selects_pseudo_element()

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__head.specificity.add(self.__tail.specificity)

    @property
    def tail(self) -> CssCombinableSelector:
        return self.__tail

    def to_css(self) -> str:
        return self.__head.to_css() + self.__tail.to_css()