from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules import cssspecifieddeclaration
    from aspose.words_foss.rw.html.css.rules.values import cssvalue
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    cssspecifieddeclaration = _lazy_import(globals(), 'cssspecifieddeclaration', 'aspose.words_foss.rw.html.css.rules', 'cssspecifieddeclaration')
    cssvalue = _lazy_import(globals(), 'cssvalue', 'aspose.words_foss.rw.html.css.rules.values', 'cssvalue')
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlNavElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return
        # User agent (default) style.
        cssDeclarations.add_or_replace(
            cssspecifieddeclaration.CssSpecifiedDeclaration("display", cssvalue.CssValue.block())
        )