from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.css.rules.selectors.csscombinator import CssCombinator

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinableselector import CssCombinableSelector


class CssAdjacentSiblingCombinator(CssCombinator):
    def __init__(self, selector: 'CssCombinableSelector') -> None:
        super().__init__(selector)

    def get_preferable_style_name(self) -> str:
        return " + " + self.selector.get_preferable_style_name()

    def to_css(self) -> str:
        return " + " + self.selector.to_css()