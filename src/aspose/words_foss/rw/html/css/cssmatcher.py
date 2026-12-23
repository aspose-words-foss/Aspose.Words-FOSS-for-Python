from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssidselector import CssIdSelector
    from aspose.words_foss.rw.html.css.cssmatchedrules import CssMatchedRules
    from aspose.words_foss.rw.html.css.cssrulematcher import CssRuleMatcher
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssIdSelector = _lazy_import(globals(), 'CssIdSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssidselector', 'CssIdSelector')
    CssMatchedRules = _lazy_import(globals(), 'CssMatchedRules', 'aspose.words_foss.rw.html.css.cssmatchedrules', 'CssMatchedRules')
    CssRuleMatcher = _lazy_import(globals(), 'CssRuleMatcher', 'aspose.words_foss.rw.html.css.cssrulematcher', 'CssRuleMatcher')
    CssStyleRule = _lazy_import(globals(), 'CssStyleRule', 'aspose.words_foss.rw.html.css.rules.cssstylerule', 'CssStyleRule')


class CssMatcher:
    def __init__(self, cssRules: list[CssStyleRule], documentMode: CssDocumentMode) -> None:
        # It's important that we initialize the document mode value before we start caching rules with ID selectors.
        # Otherwise, normalization of ID values won't work correctly.
        self.__document_mode: CssDocumentMode = documentMode
        self.__depth: int = 0
        self.__rules_declarations_matched_by_id_selector: dict[str, list[CssDeclarationCollection]] = {}

        rule_matchers: list[CssRuleMatcher] = []
        for rule in cssRules:
            # SPEED - In order to speed up matching of ID selectors, we collect rules matched by each ID selector into
            # a dictionary.
            if self.cache_rule_with_id_selector(rule):
                # If the rule contains any other selector types in addition to ID selectors, we split the rule into two
                # parts: one with ID selectors and another with all other selectors.
                # This is needed to preserve the order of rule matching.
                if len(rule.selectors) > 1:
                    non_id_selectors = []
                    for selector in rule.selectors:
                        if not isinstance(selector, CssIdSelector):
                            non_id_selectors.append(selector)
                    if len(non_id_selectors) > 0:
                        non_id_selectors_rule = CssStyleRule(non_id_selectors, rule.declarations)
                        rule_matchers.append(CssRuleMatcher(non_id_selectors_rule, documentMode))
            else:
                rule_matchers.append(CssRuleMatcher(rule, documentMode))
        self.__rule_matchers: list[CssRuleMatcher] = rule_matchers

    def cache_rule_with_id_selector(self, rule: CssStyleRule) -> bool:
        rule_contains_css_id_selectors = False
        for css_selector in rule.selectors:
            if isinstance(css_selector, CssIdSelector):
                css_id_selector = css_selector

                element_id = self.normalize_element_id(css_id_selector.id)
                matched_rules_declarations = self.__rules_declarations_matched_by_id_selector.get(element_id)
                if matched_rules_declarations is None:
                    matched_rules_declarations = []
                    self.__rules_declarations_matched_by_id_selector[element_id] = matched_rules_declarations
                matched_rules_declarations.append(rule.declarations)
                rule_contains_css_id_selectors = True
        return rule_contains_css_id_selectors

    def match_css_rules_by_css_id_selector(self, element: IElementProvider) -> CssMatchedRules:
        matched_rules = None

        element_id = element.get_attribute_value("id")
        if element_id is not None:
            element_id = self.normalize_element_id(element_id)

            rules_declarations_matched_by_id = self.__rules_declarations_matched_by_id_selector.get(element_id)
            if rules_declarations_matched_by_id is not None:
                matched_rules = CssMatchedRules()
                id_selector = CssIdSelector(element_id)
                for rule_declarations in rules_declarations_matched_by_id:
                    selector_list = [id_selector]
                    matched_rules.add(selector_list, rule_declarations)

        return matched_rules

    def normalize_element_id(self, id: str) -> str:
        return id.lower() if self.__document_mode == CssDocumentMode.Quirks else id

    def pop(self) -> None:
        self.__depth -= 1
        for rule_matcher in self.__rule_matchers:
            rule_matcher.pop()

    def push(self, element: IElementProvider) -> CssMatchedRules:
        self.__depth += 1
        # SPEED - In order to speed up matching of ID selectors, we match them separately from other types of selectors.
        # For ID selectors, we get matched CSS rules directly by element's ID value from a dictionary.
        matched_rules = self.match_css_rules_by_css_id_selector(element)

        for rule_matcher in self.__rule_matchers:
            matched_selectors = rule_matcher.push(element)
            if matched_selectors is not None:
                if matched_rules is None:
                    matched_rules = CssMatchedRules()

                matched_rules.add(matched_selectors, rule_matcher.declarations)

        if matched_rules is None:
            matched_rules = CssMatchedRules.Empty
        return matched_rules