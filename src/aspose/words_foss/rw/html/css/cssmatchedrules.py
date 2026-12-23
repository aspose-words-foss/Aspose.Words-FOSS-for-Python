from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    CssStyleRule = _lazy_import(globals(), 'CssStyleRule', 'aspose.words_foss.rw.html.css.rules.cssstylerule', 'CssStyleRule')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')


class CssMatchedRules:
    Empty: CssMatchedRules
    __empty_rules: list[CssStyleRule] = []

    def __init__(self) -> None:
        self.__element_rules: list[CssStyleRule] = []
        self.__pseudo_element_rules: dict[HtmlElementPart, list[CssStyleRule]] = None  # null until a pseudo-element rule is added

    def add(self, selectors: list[CssSelector], declarations: CssDeclarationCollection) -> None:
        self.pick_selectors_and_add_rule(HtmlElementPart.Element, selectors, declarations)
        self.pick_selectors_and_add_rule(HtmlElementPart.Before, selectors, declarations)
        self.pick_selectors_and_add_rule(HtmlElementPart.After, selectors, declarations)
        # Other pseudo-element types are not supported at the moment.

    def add_rule(self, part: HtmlElementPart, rule: CssStyleRule) -> None:
        if part == HtmlElementPart.Element:
            self.__element_rules.append(rule)
        else:
            if self.__pseudo_element_rules is None:
                self.__pseudo_element_rules = {}
            rules = dictionaryextension.get_value_or_null(self.__pseudo_element_rules, part)
            if rules is None:
                rules = []
                self.__pseudo_element_rules[part] = rules
            rules.append(rule)

    def get_rules(self, part: HtmlElementPart) -> list[CssStyleRule]:
        if part == HtmlElementPart.Element:
            rules = self.__element_rules
        elif self.__pseudo_element_rules is not None:
            rules = dictionaryextension.get_value_or_null(self.__pseudo_element_rules, part)
            if rules is None:
                rules = CssMatchedRules.__empty_rules
        else:
            rules = CssMatchedRules.__empty_rules
        return rules

    def get_selectors(self, part: HtmlElementPart) -> list[CssSelector]:
        result: list[CssSelector] = []
        rules = self.get_rules(part)
        if rules is not None:
            for element_rule in rules:
                for selector in element_rule.selectors:
                    result.append(selector)
        return result

    def pick_selectors_and_add_rule(self, part: HtmlElementPart, selectors: list[CssSelector], declarations: CssDeclarationCollection) -> None:
        picked_selectors: list[CssSelector] = []

        # Pick selectors that match the given part of the element.
        for selector in selectors:
            if selector.selected_part == part:
                picked_selectors.append(selector)

        # Create and store a new rule containing only selectors that match the given part of the element.
        if len(picked_selectors) > 0:
            picked_selectors_array = list(picked_selectors)
            self.add_rule(part, CssStyleRule(picked_selectors_array, declarations))


CssMatchedRules.Empty = CssMatchedRules()