from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider


class HtmlPlaintextElementDef(HtmlElementDef):
    __default_style: CssDeclarationCollection = CssDeclarationCollection(
        CssSpecifiedDeclaration("display", CssValue.block()),
        CssSpecifiedDeclaration("font-family", CssFontFamilyPropertyValue(CssValue.monospace())),
        CssSpecifiedDeclaration("white-space", CssValue.pre()),
    )

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(HtmlPlaintextElementDef.__default_style)