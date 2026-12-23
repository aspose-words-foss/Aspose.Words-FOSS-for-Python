from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
from aspose.words_foss.rw.html.css.cssunit import CssUnit
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class HtmlFigureElementDef(HtmlElementDef):
    __forty_px: CssValue = CssLengthValue(40.0, CssUnit.Px)
    __default_style: CssDeclarationCollection = CssDeclarationCollection(
        CssSpecifiedDeclaration("display", CssValue.block()),
        CssSpecifiedDeclaration("margin-left", __forty_px),
        CssSpecifiedDeclaration("margin-right", __forty_px),
    )

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(HtmlFigureElementDef.__default_style)