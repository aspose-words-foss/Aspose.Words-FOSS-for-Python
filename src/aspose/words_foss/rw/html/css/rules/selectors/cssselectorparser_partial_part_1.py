from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.cssadjacentsiblingcombinator import CssAdjacentSiblingCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator import CssChildCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinableselector import CssCombinableSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinator import CssCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csscomplexselector import CssComplexSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector import CssCompoundSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator import CssDescendantCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.cssgeneralsiblingcombinator import CssGeneralSiblingCombinator
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixes import CssNamespacePrefixes
    from aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector import CssPseudoElementSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssAdjacentSiblingCombinator = _lazy_import(globals(), 'CssAdjacentSiblingCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssadjacentsiblingcombinator', 'CssAdjacentSiblingCombinator')
    CssChildCombinator = _lazy_import(globals(), 'CssChildCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator', 'CssChildCombinator')
    CssComplexSelector = _lazy_import(globals(), 'CssComplexSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscomplexselector', 'CssComplexSelector')
    CssCompoundSelector = _lazy_import(globals(), 'CssCompoundSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector', 'CssCompoundSelector')
    CssDescendantCombinator = _lazy_import(globals(), 'CssDescendantCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator', 'CssDescendantCombinator')
    CssGeneralSiblingCombinator = _lazy_import(globals(), 'CssGeneralSiblingCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssgeneralsiblingcombinator', 'CssGeneralSiblingCombinator')
    CssPseudoElementSelector = _lazy_import(globals(), 'CssPseudoElementSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector', 'CssPseudoElementSelector')
    CssToken = _lazy_import(globals(), 'CssToken', 'aspose.words_foss.rw.html.css.parser.csstoken', 'CssToken')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssSelectorParser_partial_part_1:
    """Part 1 of CssSelectorParser: the entry point, the combinators and the selector."""

    @staticmethod
    def parse(tokens: list[CssToken], declaredCssNamespaces: CssNamespacePrefixes) -> CssSelector:
        from aspose.words_foss.rw.html.css.rules.selectors.cssselectorparser import CssSelectorParser

        parser = CssSelectorParser(tokens, declaredCssNamespaces)
        return parser.parse_selector()

    def parse_adjacent_sibling_combinator(self) -> CssAdjacentSiblingCombinator:
        # Read a combinator token.
        combinator_token = self.read_token_and_advance(CssTokenType.Delim)
        if (combinator_token is None) or (combinator_token.value != '+'):
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Read the right-hand selector.
        right = self.parse_combinable_selector()
        if right is None:
            # Error. Cannot parse the right-hand selector.
            return None

        return CssAdjacentSiblingCombinator(right)

    def parse_child_combinator(self) -> CssChildCombinator:
        # Read a combinator token.
        combinator_token = self.read_token_and_advance(CssTokenType.Delim)
        if (combinator_token is None) or (combinator_token.value != '>'):
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Read the right-hand selector.
        right = self.parse_combinable_selector()
        if right is None:
            # Error. Cannot parse the right-hand selector.
            return None

        return CssChildCombinator(right)

    def parse_combinable_selector(self) -> CssCombinableSelector:
        head = self.parse_simple_selector()
        if head is None:
            # Error. Cannot parse the head selector.
            return None

        compound_parts = self.parse_compound_selector_parts()
        if compound_parts is None:
            # An error has occurred while parsing compound selector parts.
            return None

        # It might be just a simple selector, without compound parts.
        if len(compound_parts) == 0:
            return head

        # It is a compound selector consisting of more than one part. Let's reconstruct it.
        compound_parts.insert(0, head)
        compound_selector = compound_parts[len(compound_parts) - 1]
        for i in range(len(compound_parts) - 2, -1, -1):
            part = compound_parts[i]
            if isinstance(part, CssPseudoElementSelector):
                # No more than one pseudo-element selector is allowed per compound selector.
                # The pseudo-element selector must be the last item of a compound selector.
                return None
            compound_selector = CssCompoundSelector(part, compound_selector)
        return compound_selector

    def parse_combinators(self) -> list[CssCombinator]:
        combinators = []
        while not self._CssSelectorParser__current_token.is_eof():
            if self._CssSelectorParser__current_token.is_whitespace() and (
                self._CssSelectorParser__next_token.is_delim('+')
                or self._CssSelectorParser__next_token.is_delim('>')
                or self._CssSelectorParser__next_token.is_delim('~')
            ):
                self.skip_whitespace()

            current_token = self._CssSelectorParser__current_token
            if current_token.is_delim('+'):
                combinator = self.parse_adjacent_sibling_combinator()
            elif current_token.is_delim('>'):
                combinator = self.parse_child_combinator()
            elif current_token.is_delim('~'):
                combinator = self.parse_general_sibling_combinator()
            elif current_token.is_whitespace():
                combinator = self.parse_descendant_combinator()
            else:
                # Parsing error. Unexpected token.
                return None

            if combinator is None:
                # Error. Cannot parse the combinator.
                return None
            combinators.append(combinator)

        return combinators

    def parse_descendant_combinator(self) -> CssDescendantCombinator:
        # Read whitespace combinator.
        if self.read_token_and_advance(CssTokenType.Whitespace) is None:
            # Error. Unexpected token.
            return None

        # Read the right-hand selector.
        right = self.parse_combinable_selector()
        if right is None:
            # Error. Cannot parse the right-hand selector.
            return None

        return CssDescendantCombinator(right)

    def parse_general_sibling_combinator(self) -> CssGeneralSiblingCombinator:
        # Read a combinator token.
        combinator_token = self.read_token_and_advance(CssTokenType.Delim)
        if (combinator_token is None) or (combinator_token.value != '~'):
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Read the right-hand selector.
        right = self.parse_combinable_selector()
        if right is None:
            # Error. Cannot parse the right-hand selector.
            return None

        return CssGeneralSiblingCombinator(right)

    def parse_selector(self) -> CssSelector:
        self._CssSelectorParser__token_index = 0
        tokens = self._CssSelectorParser__tokens
        if (tokens is None) or (self._CssSelectorParser__token_index >= len(tokens)):
            # Parsing error. The list of tokens is empty.
            return None

        # Pre-fetch tokens.
        index = self._CssSelectorParser__token_index
        self._CssSelectorParser__current_token = (
            tokens[index] if index < len(tokens) else CssToken.Eof
        )
        next_token_index = index + 1
        self._CssSelectorParser__next_token = (
            tokens[next_token_index] if next_token_index < len(tokens) else CssToken.Eof
        )

        head = self.parse_combinable_selector()
        if head is None:
            # Error. Cannot parse the head selector.
            return None

        # A selector can contain zero or more combinators.
        combinators = self.parse_combinators()
        if combinators is None:
            # Error while parsing combinators.
            return None

        # If a selector contains one or more combinators, it is a complex selector.
        if len(combinators) > 0:
            # Only the last selector in a combination is allowed to select a pseudo-element.
            if head.selects_pseudo_element():
                # Error. The head selector is invalid.
                return None

            for i in range(len(combinators) - 1):
                combinator = combinators[i]
                if combinator.selector.selects_pseudo_element():
                    # Error. One of combinators is invalid.
                    return None

            return CssComplexSelector(head, combinators)

        # Otherwise, it is a simple selector.
        return head