from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')


class HtmlSelectElementDef(HtmlElementDef):
    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_overridable_font_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-family", CssFontFamilyPropertyValue(CssIdentifierValue("sans-serif"))))

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        pass