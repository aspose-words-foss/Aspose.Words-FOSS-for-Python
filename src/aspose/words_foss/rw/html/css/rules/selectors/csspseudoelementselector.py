from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')


class CssPseudoElementSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(0, 0, 1)

    def __init__(self, part: HtmlElementPart, name: str) -> None:
        super().__init__()
        self.__part: HtmlElementPart = part
        self.__name: str = name

    def make_preferable_style_name(self) -> str:
        return self.__name

    @property
    def selected_part(self) -> HtmlElementPart:
        return self.__part

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # Pseudo-elements always exist. If an element itself is selected, all its pseudo-elements are selected as well.
        return True

    def selects_pseudo_element(self) -> bool:
        return True

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return CssPseudoElementSelector.__specificity

    def to_css(self) -> str:
        pseudo_element_is_defined_in_css21 = (
            self.__part == HtmlElementPart.Before
            or self.__part == HtmlElementPart.After
            or self.__part == HtmlElementPart.FirstLetter
            or self.__part == HtmlElementPart.FirstLine
        )

        # In CSS 2.1, the 'one-colon' syntax was used for pseudo-elements. For example, ':before' instead of '::before'.
        prefix = ":" if pseudo_element_is_defined_in_css21 else "::"

        return prefix + self.__name