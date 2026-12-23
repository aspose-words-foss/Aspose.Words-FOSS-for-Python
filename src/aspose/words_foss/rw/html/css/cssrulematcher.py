from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssRuleMatcher:
    def __init__(self, rule: CssStyleRule, documentMode: CssDocumentMode) -> None:
        self.__depth: int = 0
        self.__declarations: CssDeclarationCollection = rule.declarations
        self.__selector_matchers: list[CssSelectorMatcher] = [
            selector.create_matcher(documentMode) for selector in rule.selectors
        ]

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    def pop(self) -> None:
        self.__depth -= 1
        for selector_matcher in self.__selector_matchers:
            selector_matcher.pop()

    def push(self, element: IElementProvider) -> list[CssSelector]:
        self.__depth += 1

        matched_selectors = None
        for selector_matcher in self.__selector_matchers:
            matches = selector_matcher.push(element)
            if matches:
                if matched_selectors is None:
                    matched_selectors = []
                matched_selectors.append(selector_matcher.selector)

        return matched_selectors