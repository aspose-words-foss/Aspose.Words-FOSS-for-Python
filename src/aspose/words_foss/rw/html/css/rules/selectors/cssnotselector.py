from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssNotSelector(CssPseudoClassSelector):

    def __init__(self, argument: CssSimpleSelector) -> None:
        super().__init__()

        self.__argument: CssSimpleSelector = argument

    def make_preferable_style_name(self) -> str:
        return "not(" + self.__argument.to_css() + ")"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        return not self.__argument.selects(element, documentMode)

    @property
    def specificity(self) -> CssSelectorSpecificity:
        # The :not() pseudo-class itself is not counted.
        return self.__argument.specificity

    def to_css(self) -> str:
        return ":not(" + self.__argument.to_css() + ")"