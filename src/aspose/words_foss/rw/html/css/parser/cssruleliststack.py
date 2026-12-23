from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssmediaquerylist import CssMediaQueryList
    from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssRuleListStack:
    def __init__(self) -> None:
        self.__top_level_rule_list: list[CssRule] = []
        self.__nested_rule_lists: list[list[CssRule]] = []
        self.__nested_media_rule_queries: list[CssMediaQueryList] = []

    def begin_nested_media_rule(self, mediaQueryList: CssMediaQueryList) -> None:
        media_rule_nested_rules: list[CssRule] = []
        self.__nested_rule_lists.append(media_rule_nested_rules)
        self.__nested_media_rule_queries.append(mediaQueryList)

    @property
    def current_media_query_list(self) -> CssMediaQueryList:
        if self.is_top_level:
            return None
        if len(self.__nested_media_rule_queries) == 0:
            raise InvalidOperationException("Stack empty.")
        return self.__nested_media_rule_queries[-1]

    @property
    def current_rule_list(self) -> list[CssRule]:
        if self.is_top_level:
            return self.__top_level_rule_list
        if len(self.__nested_rule_lists) == 0:
            raise InvalidOperationException("Stack empty.")
        return self.__nested_rule_lists[-1]

    def end_nested_media_rule(self) -> None:
        if len(self.__nested_rule_lists) == 0 or len(self.__nested_media_rule_queries) == 0:
            raise InvalidOperationException("The stack of nested rule lists is empty.")
        self.__nested_media_rule_queries.pop()
        self.__nested_rule_lists.pop()

    @property
    def is_top_level(self) -> bool:
        return len(self.__nested_rule_lists) == 0