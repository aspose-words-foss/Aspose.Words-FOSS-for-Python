from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.csslistruleprelude import CssListRulePrelude
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from dotnet.encoding import StringBuilder
else:
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssListRule(CssRule):
    def __init__(self, prelude: CssListRulePrelude, declarations: CssDeclarationCollection) -> None:
        super().__init__(CssRuleType.List)
        self.__prelude = prelude
        self.__declarations = declarations

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    @property
    def prelude(self) -> CssListRulePrelude:
        return self.__prelude

    def to_css(self) -> str:
        css_builder = StringBuilder()
        css_builder.append(self.__prelude.to_css())
        css_builder.append(" { ")
        css_builder.append(self.__declarations.get_shorthand_version().to_css())
        css_builder.append(" }")
        return css_builder.to_string()