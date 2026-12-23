from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder


class HtmlInsElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return
        # User agent (default) style.
        #
        # WORDSNET-13034 Browsers apply 'text-decoration: underline' to <ins> elements but MS Word ignores this
        # default style. Insertion revisions appear underlined in MS Word without additional formatting. We mimic
        # MS Word's behavior and don't apply the default 'text-decoration' on <ins> elements.
        pass