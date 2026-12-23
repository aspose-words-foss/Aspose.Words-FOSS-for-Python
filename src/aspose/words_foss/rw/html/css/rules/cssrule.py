from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType


class CssRule:
    def __init__(self, type: CssRuleType) -> None:
        self.__type: CssRuleType = type

    def to_css(self) -> str:
        raise NotImplementedError

    def to_string(self) -> str:
        return self.to_css()

    def __str__(self) -> str:
        return self.to_string()

    @property
    def type_(self) -> CssRuleType:
        return self.__type