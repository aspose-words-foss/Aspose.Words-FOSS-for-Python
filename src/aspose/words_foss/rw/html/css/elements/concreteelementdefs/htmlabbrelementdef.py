from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlAbbrElementDef(HtmlElementDef):
    __default_style: CssDeclarationCollection = CssDeclarationCollection(
        CssSpecifiedDeclaration("border-bottom-style", CssValue.dotted()),
        CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()),
    )

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return
        # User agent (default) style.
        if element.get_attribute_value("title") is not None:
            cssDeclarations.add_or_replace(HtmlAbbrElementDef.__default_style)