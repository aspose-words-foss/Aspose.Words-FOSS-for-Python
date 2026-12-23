from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlSupElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_overridable_font_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_overridable_font_styles(self, element, cssDeclarations)
            return
        # User agent (default) style.
        if not self.__apply_formatting_as_ms_word:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-size", CssValue.smaller()))

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return
        # User agent (default) style.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.super()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("line-height", CssValue.normal()))