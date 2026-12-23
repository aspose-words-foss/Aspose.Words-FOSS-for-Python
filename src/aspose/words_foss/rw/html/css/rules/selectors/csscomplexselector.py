from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinator import CssCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator import CssDescendantCombinator
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    CssDescendantCombinator = _lazy_import(globals(), 'CssDescendantCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator', 'CssDescendantCombinator')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinableselector import CssCombinableSelector


class CssComplexSelector(CssSelector):
    def __init__(self, left: 'CssCombinableSelector', combinators: list[CssCombinator]) -> None:

        self.__left_selector: 'CssCombinableSelector' = left
        self.__combinators: list[CssCombinator] = combinators

        self.__specificity: CssSelectorSpecificity = left.specificity
        for combinator in combinators:
            self.__specificity = self.__specificity.add(combinator.selector.specificity)

    def create_matcher(self, documentMode: CssDocumentMode) -> CssSelectorMatcher:
        from aspose.words_foss.rw.html.css.csscomplexselectormatcher import CssComplexSelectorMatcher
        return CssComplexSelectorMatcher(self, documentMode)

    def make_preferable_style_name(self) -> str:
        result = StringBuilder()
        result.append(self.__left_selector.get_preferable_style_name())
        for combinator in self.__combinators:
            result.append(combinator.get_preferable_style_name())
        return result.to_string()

    @property
    def selected_part(self) -> HtmlElementPart:
        # Only the last selector in a combination is allowed to select a pseudo-element. All other selectors select
        # the real element itself and there is no need to check them.
        return self.__combinators[len(self.__combinators) - 1].selector.selected_part

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__specificity

    def to_combinator_array(self) -> list[CssCombinator]:
        result = [CssDescendantCombinator(self.__left_selector)]
        for combinator in self.__combinators:
            result.append(combinator)
        return result

    def to_css(self) -> str:
        result = StringBuilder()
        result.append(self.__left_selector.to_css())
        for combinator in self.__combinators:
            result.append(combinator.to_css())
        return result.to_string()