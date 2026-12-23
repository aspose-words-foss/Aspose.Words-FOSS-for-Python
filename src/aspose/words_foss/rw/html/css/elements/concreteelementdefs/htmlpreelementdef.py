from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlPreElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        cssDeclarations.add_or_replace(
            CssSpecifiedDeclaration("font-family", CssFontFamilyPropertyValue(CssValue.monospace()))
        )
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.pre()))

        # Presentational hints.

        if element.get_attribute_value("wrap") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.pre_wrap()))