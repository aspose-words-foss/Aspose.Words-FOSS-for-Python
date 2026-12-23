from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssmediaquerylist import CssMediaQueryList
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
else:
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')


class CssImportRule(CssRule):
    def __init__(self, url: str, mediaQuery: CssMediaQueryList) -> None:
        super().__init__(CssRuleType.Import)

        self.__url = url
        self.__media_query = mediaQuery

    @property
    def media_query(self) -> CssMediaQueryList:
        return self.__media_query

    def to_css(self) -> str:
        return "@import url('" + self.__url + "') " + str(self.__media_query) + ";"

    @property
    def url(self) -> str:
        return self.__url