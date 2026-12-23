from __future__ import annotations

from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator import CssChildCombinator
    from aspose.words_foss.rw.html.css.csscombinableselectormatcher import CssCombinableSelectorMatcher
    from aspose.words_foss.rw.html.css.rules.selectors.csscomplexselector import CssComplexSelector
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    CssChildCombinator = _lazy_import(globals(), 'CssChildCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator', 'CssChildCombinator')
    CssCombinableSelectorMatcher = _lazy_import(globals(), 'CssCombinableSelectorMatcher', 'aspose.words_foss.rw.html.css.csscombinableselectormatcher', 'CssCombinableSelectorMatcher')
    CssComplexSelector = _lazy_import(globals(), 'CssComplexSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscomplexselector', 'CssComplexSelector')


class CssCombinableSelector(CssSelector):

    def child_of(self, ancestor: CssCombinableSelector) -> CssComplexSelector:
        # Only the last selector in a combination is allowed to select a pseudo-element.
        # For example, 'div:before > p:after' is an invalid CSS selector.

        combinators = [CssChildCombinator(self)]
        return CssComplexSelector(ancestor, combinators)

    def create_matcher(self, documentMode: CssDocumentMode) -> CssSelectorMatcher:
        return CssCombinableSelectorMatcher(self, documentMode)

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        raise NotImplementedError

    def selects_pseudo_element(self) -> bool:
        # Most descendant classes do not reference a pseudo-element.
        return False