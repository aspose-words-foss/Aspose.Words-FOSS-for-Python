from __future__ import annotations
from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intstack import IntStack
    from aspose.words_foss.rw.html.css.rules.selectors.cssadjacentsiblingcombinator import CssAdjacentSiblingCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator import CssChildCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csscombinator import CssCombinator
    from aspose.words_foss.rw.html.css.rules.selectors.csscomplexselector import CssComplexSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator import CssDescendantCombinator
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    IntStack = _lazy_import(globals(), 'IntStack', 'aspose.foundation.collections.auto.intstack', 'IntStack')
    CssAdjacentSiblingCombinator = _lazy_import(globals(), 'CssAdjacentSiblingCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssadjacentsiblingcombinator', 'CssAdjacentSiblingCombinator')
    CssChildCombinator = _lazy_import(globals(), 'CssChildCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.csschildcombinator', 'CssChildCombinator')
    CssDescendantCombinator = _lazy_import(globals(), 'CssDescendantCombinator', 'aspose.words_foss.rw.html.css.rules.selectors.cssdescendantcombinator', 'CssDescendantCombinator')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssComplexSelectorMatcher(CssSelectorMatcher):
    def __init__(self, selector: CssComplexSelector, documentMode: CssDocumentMode) -> None:
        super().__init__(selector, documentMode)
        self.__current_combinator_indexes: IntStack = IntStack()
        self.__subtree_roots: IntStack = IntStack()
        self.__combinators: list[CssCombinator] = selector.to_combinator_array()
        count = len(self.__combinators)
        self.__combinator_index_transitions: list[int] = [0] * count

        # The transition table links each combinator to the next descendant combinator on its left.
        combinator_index = count - 1
        self.__combinator_index_transitions[count - 1] = combinator_index
        for i in range(count - 1, 0, -1):
            if isinstance(self.__combinators[i], CssDescendantCombinator):
                self.__combinator_index_transitions[i - 1] = combinator_index
                combinator_index = i - 1
            else:
                # These transitions are not required and we fill them for debug purposes only.
                self.__combinator_index_transitions[i - 1] = -1

        # First level states to start with.
        self.__current_combinator_indexes.push(combinator_index)
        self.__subtree_roots.push(0)

    def matches(self, element: IElementProvider, combinatorIndex: int, elementLevel: int, subtreeRootLevel: int) -> bool:

        if element is None:
            return False

        if not self.__combinators[combinatorIndex].selector.selects(element, self.document_mode):
            return False

        # Matched the rightmost selector of a sub-expression. Also check selectors to the left of the matched one.
        combinator = self.__combinators[combinatorIndex]
        # Sub-expressions are bounded by descendant combinators.
        if isinstance(combinator, CssDescendantCombinator):
            return True

        from aspose.words_foss.rw.html.css.rules.selectors.cssgeneralsiblingcombinator import CssGeneralSiblingCombinator

        if isinstance(combinator, CssGeneralSiblingCombinator):
            # Go left through the siblings until we match another element.
            prev_element = element.get_previous_sibling_element()
            while prev_element is not None:
                if self.matches(prev_element, combinatorIndex - 1, elementLevel, subtreeRootLevel):
                    return True
                prev_element = prev_element.get_previous_sibling_element()
            return False

        if isinstance(combinator, CssAdjacentSiblingCombinator):
            # Go left by one element.
            return self.matches(element.get_previous_sibling_element(), combinatorIndex - 1, elementLevel, subtreeRootLevel)

        if isinstance(combinator, CssChildCombinator):
            # Go up by one level, never beyond the current subtree root.
            return (elementLevel > subtreeRootLevel) and self.matches(
                element.get_parent_element(), combinatorIndex - 1, elementLevel - 1, subtreeRootLevel)

        raise InvalidOperationException("Unknown combinator type.")

    def pop(self) -> None:
        self.__current_combinator_indexes.pop()
        self.__subtree_roots.pop()

    def push(self, element: IElementProvider) -> bool:

        combinator_index = self.__current_combinator_indexes.peek()
        subtree_root_level = self.__subtree_roots.peek()

        # Implicit (anonymous) elements are not in the HTML tree and cannot be selected by selectors.
        matched = (not element.is_implicit) and self.matches(
            element, combinator_index, self.__current_combinator_indexes.count, subtree_root_level)

        # If the current sub-expression has been matched, at the next level we look for the next sub-expression.
        next_level_combinator_index = (
            self.__combinator_index_transitions[combinator_index] if matched else combinator_index
        )
        self.__current_combinator_indexes.push(next_level_combinator_index)

        if next_level_combinator_index != combinator_index:
            subtree_root_level = self.__current_combinator_indexes.count
        self.__subtree_roots.push(subtree_root_level)

        return matched and (combinator_index == (len(self.__combinators) - 1))