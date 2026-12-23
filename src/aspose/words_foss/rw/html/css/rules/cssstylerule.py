from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.cssstyle import CssStyle
    from dotnet.encoding import StringBuilder
else:
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    CssStyle = _lazy_import(globals(), 'CssStyle', 'aspose.words_foss.rw.html.css.cssstyle', 'CssStyle')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssStyleRule(CssRule):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, selector: CssSelector, declarations: CssDeclarationCollection, /) -> None: ...

    @overload
    def __init__(self, selectors: list[CssSelector], declarations: CssDeclarationCollection, /) -> None: ...

    @overload
    def __init__(self, selector: CssSelector, style: CssStyle, /) -> None: ...

    @overload
    def __init__(self, selectors: list[CssSelector], style: CssStyle, /) -> None: ...

    def __init__(self, selector: CssSelector | list[CssSelector] = ..., declarations: CssDeclarationCollection | CssStyle = ..., /) -> None:
        if selector is ...:
            super().__init__(CssRuleType.Style)
            self.__selectors = None
            self.__declarations = None
            return
        if isinstance(selector, list):
            selectors = selector
        else:
            selectors = [selector]
        if isinstance(declarations, CssStyle):
            declarations = declarations.get_declarations()
        CssStyleRule.__init__(self)
        self.__selectors = selectors
        self.__declarations = declarations

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    @property
    def selectors(self) -> list[CssSelector]:
        return self.__selectors

    def to_css(self) -> str:
        result = StringBuilder()
        for selector in self.selectors:
            if result.length > 0:
                result.append(", ")
            result.append(selector.to_css())
        result.append(" { ")
        result.append(self.declarations.get_shorthand_version().to_css())
        result.append(" }")
        return result.to_string()