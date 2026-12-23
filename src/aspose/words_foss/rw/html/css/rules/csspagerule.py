from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from aspose.words_foss.rw.html.css.rules.csspageselector import CssPageSelector
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')


class CssPageRule(CssRule):
    def __init__(self, pageSelector: CssPageSelector, declarations: CssDeclarationCollection) -> None:
        super().__init__(CssRuleType.Page)

        self.__selector = pageSelector
        self.__declarations = declarations

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    @property
    def selector(self) -> CssPageSelector:
        return self.__selector

    def to_css(self) -> str:
        css = StringBuilder()
        css.append("@page")

        selector_css = self.selector.to_css()
        if stringutil.has_chars(selector_css):
            css.append(' ')
            css.append(selector_css)

        css.append(" { ")
        css.append(self.declarations.get_shorthand_version().to_css())
        css.append(" }")
        return css.to_string()