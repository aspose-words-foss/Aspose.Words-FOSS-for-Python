from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssmediaquerylist import CssMediaQueryList
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from dotnet.encoding import StringBuilder
else:
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssMediaRule(CssRule):
    def __init__(self, mediaQueryList: CssMediaQueryList, rules: list[CssRule]) -> None:
        super().__init__(CssRuleType.Media)

        self.__media_query_list = mediaQueryList
        self.__rules = rules

    @property
    def media_query_list(self) -> CssMediaQueryList:
        return self.__media_query_list

    @property
    def rules(self) -> list[CssRule]:
        return self.__rules

    def to_css(self) -> str:
        result = StringBuilder()
        result.append("@media ")
        result.append(str(self.__media_query_list))
        result.append(" { ")
        is_first_rule = True
        for rule in self.__rules:
            if not is_first_rule:
                result.append(' ')
            is_first_rule = False
            result.append(rule.to_css())
        result.append(" }")
        return result.to_string()